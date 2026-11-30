#!/usr/bin/env python3
"""Build the ROM-free Windows package for the Kingyo Chuuihou! 3-language port.

The package contains the executable, the launcher assets, the three Chinese
IPS patches (Traditional / Simplified / Cantonese), the patch tool, the
screenshots and the README -- but no ROM image at all. The player patches
their own clean Japanese ROM and drops the result into roms\\.
"""
import hashlib
import os
import shutil
import sys
import zipfile

ROOT = "/home/ashleyyan/.openclaw/workspace/projects/kingyo-recomp"
SRC = os.path.join(ROOT, "build-win64")
STAGE = os.path.join(ROOT, "release-zh-win64-norom")
ZIP = os.path.join(ROOT, "kingyo-chuihou-3lang-win64-norom.zip")
IPSDIR = "/tmp/kingyo"

PATCHES = [
    ("Kingyo_TC_v1.5.ips", "kingyo_tc.sfc", "繁體中文 (Traditional Chinese, TC v1.5)"),
    ("Kingyo_SC_v1.0.ips", "kingyo_sc.sfc", "简体中文 (Simplified Chinese, SC v1.0)"),
    ("Kingyo_HK_v1.0.ips", "kingyo_hk.sfc", "粵語（香港） (Cantonese, HK v1.0)"),
]

ROM_HINT = """呢個資料夾係故意留空嘅。

請自己準備「乾淨日文原版 ROM」，用 patches\\ 入面嘅工具打好補丁，
然後改名放喺呢度（三個語言任揀，可以放一個或者三個都放）：

  roms\\kingyo_tc.sfc     繁體中文 (Traditional Chinese, TC v1.5)
  roms\\kingyo_sc.sfc     简体中文 (Simplified Chinese, SC v1.0)
  roms\\kingyo_hk.sfc     粵語（香港） (Cantonese, HK v1.0)

原版 ROM 校驗（一定要對得上先 patch 到）：
  大小 2,097,152 bytes / 無檔頭 headerless HiROM
  CRC32 c819109c
  MD5 36a901ef2e35b960bd475de115f87e98
  SHA256 3d216694c4752c8da6600c7a896b88881297c240815e7577b40d11779a16defc
  SNES 校驗碼 0xED93

⚠️ 呢個補丁要打落「4MB 擴容版」ROM：
   先由 2MB 補 2MB 0x00 變成 4MB，再套 IPS。
   patches\\ips_tool.py 會自動幫你做齊。

最簡單做法：雙擊 patches\\打補丁.bat，揀語言再跟畫面指示做。
開機後會彈出語言選擇器，揀返相同版本即可。

詳情睇 README_ZH.txt。
"""

START_BAT = """@echo off
chcp 65001 >nul
cd /d "%~dp0"
KingyoChuuihouSNESRecomp.exe
"""


def copytree(src, dst, skip=()):
    for dirpath, dirnames, filenames in os.walk(src):
        rel = os.path.relpath(dirpath, src)
        out = os.path.join(dst, rel) if rel != "." else dst
        os.makedirs(out, exist_ok=True)
        for fn in filenames:
            if any(fn.endswith(s) for s in skip):
                continue
            shutil.copy2(os.path.join(dirpath, fn), os.path.join(out, fn))


def main():
    if os.path.isdir(STAGE):
        shutil.rmtree(STAGE)
    os.makedirs(STAGE)

    # 1. executable + runtime assets beside it
    for name in ("KingyoChuuihouSNESRecomp.exe", "config.ini", "keybinds.ini"):
        src = os.path.join(SRC, name)
        if not os.path.exists(src):
            # config.ini / keybinds.ini are written by the launcher on first
            # run, so the cross build does not produce them. Take the ones the
            # Linux build generated instead.
            src = os.path.join(ROOT, "build", name)
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(STAGE, name))
        else:
            print("WARN: missing %s" % name)
    for d in ("assets", "mods"):
        s = os.path.join(SRC, d)
        if os.path.isdir(s):
            copytree(s, os.path.join(STAGE, d))

    # 2. roms\ is deliberately empty (plus a hint)
    roms = os.path.join(STAGE, "roms")
    os.makedirs(roms)
    with open(os.path.join(roms, "請把補丁後的 ROM 放喺呢度.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(ROM_HINT)

    # 3. patches (three IPS) + tooling
    patches = os.path.join(STAGE, "patches")
    os.makedirs(patches)
    for ips, _out, _label in PATCHES:
        shutil.copy2(os.path.join(IPSDIR, ips), patches)
    shutil.copy2(os.path.join(ROOT, "scripts/ips_tool.py"), patches)
    shutil.copy2(os.path.join(ROOT, "scripts/打補丁.bat"), patches)
    shutil.copy2(os.path.join(ROOT, "docs/IPS格式說明.txt"), patches)

    # 4. screenshots
    shots = os.path.join(STAGE, "screenshots")
    os.makedirs(shots)
    shot_src = os.path.join(ROOT, "docs/screenshots")
    if os.path.isdir(shot_src):
        for png in sorted(os.listdir(shot_src)):
            if png.endswith(".png"):
                shutil.copy2(os.path.join(shot_src, png), shots)

    # 5. readme + launcher
    shutil.copy2(os.path.join(ROOT, "docs/README_ZH.txt"),
                 os.path.join(STAGE, "README_ZH.txt"))
    with open(os.path.join(STAGE, "開始遊戲.bat"), "w", newline="\r\n",
              encoding="utf-8") as fh:
        fh.write(START_BAT.replace("\n", "\r\n"))

    # 6. zip it, refusing to include any ROM
    if os.path.exists(ZIP):
        os.remove(ZIP)
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for dirpath, _dirnames, filenames in os.walk(STAGE):
            for fn in sorted(filenames):
                full = os.path.join(dirpath, fn)
                arc = os.path.relpath(full, STAGE).replace(os.sep, "/")
                zf.write(full, arc)

    # 7. verify
    with zipfile.ZipFile(ZIP) as zf:
        names = zf.namelist()
        bad = [n for n in names if n.lower().endswith(
            (".sfc", ".smc", ".bin", ".fig"))]
        big = [(n, zf.getinfo(n).file_size) for n in names
               if zf.getinfo(n).file_size > 1_000_000]
        print("zip_entries=%d" % len(names))
        print("rom_like_entries=%d %s" % (len(bad), bad))
        print("files_over_1MB=%s" % big)
        for n in names:
            print("  %-46s %9d" % (n, zf.getinfo(n).file_size))
        for ips, _out, _label in PATCHES:
            disk = open(os.path.join(IPSDIR, ips), "rb").read()
            same = zf.read("patches/%s" % ips) == disk
            print("  ips %-22s identical=%s" % (ips, same))
    h = hashlib.sha256(open(ZIP, "rb").read()).hexdigest()
    print("zip=%s size=%d sha256=%s" % (os.path.basename(ZIP),
                                        os.path.getsize(ZIP), h))
    return 0


if __name__ == "__main__":
    sys.exit(main())
