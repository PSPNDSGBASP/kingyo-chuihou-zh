# 金魚注意報！飛出吧！遊戲學園 — SNES 繁體中文移植 (TC v1.5)

**Kingyo Chuuihou! Tobidase! Game Gakuen** (Jaleco, 1994) — a Windows x64
port of the SNES original with the Traditional Chinese (TC v1.5) IPS patch
applied, and **4-player netplay** built in.

The port uses the [snesrecomp](https://github.com/RetroPortingToolKit/snesrecomp)
static-recompilation framework: the whole console (65816 CPU, PPU, DMA, audio)
is recompiled / simulated on the PC, so input latency matches the original
hardware.

⚠️ **This repository contains no ROM data.** You must own a copy of the
original Japanese cartridge and patch it yourself with the tools shipped in
the release ZIP.

---

## 1. 這個 zip 有咩 / What is in the ZIP

| 檔案 | 說明 |
|---|---|
| `KingyoChuuihouSNESRecomp.exe` | 主程式（Windows x64，無需安裝） |
| `patches/Kingyo_TC_v1.5.ips` | 繁體中文漢化補丁（IPS 格式） |
| `patches/ips_tool.py` | 打補丁工具（無 dependency，python3 就行） |
| `patches/打補丁.bat` | 一鍵打補丁（Windows，需要 Python 3） |
| `patches/IPS格式說明.txt` | 補丁格式 + 點樣打 |
| `roms/` | 【故意留空】放打好補丁嘅 ROM |
| `screenshots/` | 遊戲截圖 |
| `開始遊戲.bat` | 開始遊戲 |
| `README_ZH.txt` | 完整中文說明 |

## 2. 怎樣開始玩 / How to play

1. **準備乾淨日文原版 ROM**（2,097,152 bytes，無檔頭 headerless HiROM）：
   - CRC32 `c819109c`
   - MD5 `36a901ef2e35b960bd475de115f87e98`
   - SHA256 `3d216694c4752c8da6600c7a896b88881297c240815e7577b40d11779a16defc`
   - SNES 校驗碼 `0xED93`
2. **打補丁**：雙擊 `patches\打補丁.bat`（會自動把 ROM 由 2MB 擴容到 4MB
   再套 IPS），或者 command line：
   ```bash
   python3 patches/ips_tool.py apply "base.sfc" patches/Kingyo_TC_v1.5.ips "roms/kingyo_tc.sfc"
   ```
   打完應該係 4,194,304 bytes，CRC32 `bb4978ab`，
   SHA256 `3e4a7f97a9b3534913c6c88f4c1f6cac16bbb28f1934c6f5c589eccb2bfe6ecb`，
   SNES 校驗碼 `0x9CE1`。
3. **開始遊戲**：把 `kingyo_tc.sfc` 放入 `roms\`，雙擊 `開始遊戲.bat`。

> ⚠️ 呢個補丁要打落 **4MB 擴容版** ROM（2MB 原版 + 2MB 0x00）。
> 直接用一般 patch 工具打落 2MB 檔會出唔到 4MB，checksum 會唔對。

## 3. 4 人 netplay

- 引擎：recomp-net delay-sync（預設）+ rollback（`SNES_NET_MODE=rollback`）
- 4 個席位：2 個 controller port + 1 個 Super Multitap（預設 `SNES_MULTITAP=port1`）
- 啟動器入面揀 Netplay：一個做 host，其餘人 join（輸入 host IP）
- 大家要用同一個 build version（`VERSION` 檔）同同一個 ROM（SHA256 相同）

## 4. 由 source 自己 build

```bash
git clone --recurse-submodules <this repo>
bash tools/regen.sh --rom /path/to/kingyo_tc.sfc     # src/gen 由 ROM 生成
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release && cmake --build build -j
# Windows x64 交叉編譯
cmake -S . -B build-win64 \
      -DCMAKE_TOOLCHAIN_FILE=cmake/mingw-w64-x86_64.cmake \
      -DCMAKE_BUILD_TYPE=Release
cmake --build build-win64 -j
```

`src/gen/` 係由 ROM 生成嘅，所以唔會 commit；每位開發者自己由
自己嘅 ROM 生成。

## 5. 授權 / Licence

移植同打包：**Ashley Yan (PSPNDSGBASP)** — **CC BY-NC-SA 4.0**
（BY 署名 / NC 非商用 / SA 相同方式共享）。

原作：《金魚注意報！飛出吧！遊戲學園》Jaleco (1994)，
角色 猫部ねこ，發行 講談社 / テレビ朝日 / 東映動画。
漢化補丁 TC v1.5 為原漢化組作品，以 IPS 形式隨包附上。

本 repo 不包含任何 ROM 內容。
