# 金魚注意報！飛出吧！遊戲學園 — SNES 繁 / 簡 / 粵 三語移植

**Kingyo Chuuihou! Tobidase! Game Gakuen** (Jaleco, 1994) — a Windows x64
port of the SNES original that runs **three Chinese localizations**
(Traditional / Simplified / Cantonese) from a single executable, with
**4-player netplay** built in.

Pick the language on boot (a Win32 picker writes `lang.cfg` and remembers the
choice); the same `KingyoChuuihouSNESRecomp.exe` accepts any of the three
patched ROMs.

The port uses the [snesrecomp](https://github.com/RetroPortingToolKit/snesrecomp)
static-recompilation framework: the whole console (65816 CPU, PPU, DMA, audio)
is recompiled / simulated on the PC, so input latency matches the original
hardware.

⚠️ **This repository contains no ROM data.** You must own a copy of the
original Japanese cartridge and patch it yourself with the IPS patches and
tools shipped here / in the release ZIP.

---

## 1. 這個 zip 有咩 / What is in the ZIP

| 檔案 | 說明 |
|---|---|
| `KingyoChuuihouSNESRecomp.exe` | 主程式（Windows x64，無需安裝，一支持三語） |
| `patches/Kingyo_TC_v1.8.ips` | 繁體中文漢化補丁 v1.8（IPS 格式） |
| `patches/Kingyo_SC_v1.3.ips` | 简体中文漢化補丁 v1.3（IPS 格式） |
| `patches/Kingyo_HK_v1.3.ips` | 粵語（香港）漢化補丁 v1.3（IPS 格式） |
| `patches/ips_tool.py` | 打補丁工具（無 dependency，python3 就行） |
| `patches/打補丁.bat` | 一鍵打補丁（Windows，需要 Python 3，可揀語言） |
| `patches/IPS格式說明.txt` | 補丁格式 + 點樣打 |
| `roms/` | 【故意留空】放打好補丁嘅 ROM |
| `screenshots/` | 遊戲截圖 |
| `開始遊戲.bat` | 開始遊戲 |
| `README_ZH.txt` | 完整中文說明 |

## 1.5 截圖 / Screenshots

![三語對照圖 — 繁體 / 简体 / 粵語 / 日版](docs/screenshots/00_compare_montage.png)

以下每組都係**同一場景、同一輸入序列、同一影格序號**影嘅，所以可以直接比對。

### 玩家數選擇 / Player select
| 繁體中文 | 简体中文 | 粵語（香港） | 日版原版 |
|---|---|---|---|
| ![](docs/screenshots/player_select_tc.png) | ![](docs/screenshots/player_select_sc.png) | ![](docs/screenshots/player_select_hk.png) | ![](docs/screenshots/player_select_jp.png) |

### 角色選擇 / Character select
| 繁體中文 | 简体中文 | 粵語（香港） | 日版原版 |
|---|---|---|---|
| ![](docs/screenshots/character_select_tc.png) | ![](docs/screenshots/character_select_sc.png) | ![](docs/screenshots/character_select_hk.png) | ![](docs/screenshots/character_select_jp.png) |

### 確認畫面 / Confirm
| 繁體中文 | 简体中文 | 粵語（香港） | 日版原版 |
|---|---|---|---|
| ![](docs/screenshots/confirm_tc.png) | ![](docs/screenshots/confirm_sc.png) | ![](docs/screenshots/confirm_hk.png) | ![](docs/screenshots/confirm_jp.png) |

### 對白 / Dialogue
| 繁體中文 | 简体中文 | 粵語（香港） | 日版原版 |
|---|---|---|---|
| ![](docs/screenshots/dialogue_tc.png) | ![](docs/screenshots/dialogue_sc.png) | ![](docs/screenshots/dialogue_hk.png) | ![](docs/screenshots/dialogue_jp.png) |

> 截圖由移植版自己 render（原生 256×224，NEAREST 2×），唔係模擬器截圖。

## 2. 怎樣開始玩 / How to play

1. **準備乾淨日文原版 ROM**（2,097,152 bytes，無檔頭 headerless HiROM）：
   - CRC32 `c819109c`
   - MD5 `36a901ef2e35b960bd475de115f87e98`
   - SHA256 `3d216694c4752c8da6600c7a896b88881297c240815e7577b40d11779a16defc`
   - SNES 校驗碼 `0xED93`
2. **打補丁**：雙擊 `patches\打補丁.bat` 揀語言（會自動把 ROM 由 2MB
   擴容到 4MB 再套 IPS），或者 command line：
   ```bash
   python3 patches/ips_tool.py apply "base.sfc" patches/Kingyo_TC_v1.8.ips "roms/kingyo_tc.sfc"
   # 簡體 → Kingyo_SC_v1.3.ips → roms/kingyo_sc.sfc
   # 粵語 → Kingyo_HK_v1.3.ips → roms/kingyo_hk.sfc
   ```
3. **開始遊戲**：把 patched ROM 放入 `roms\`（檔名要係
   `kingyo_tc.sfc` / `kingyo_sc.sfc` / `kingyo_hk.sfc`），雙擊
   `開始遊戲.bat`，開機彈語言選擇器，揀返相同版本。

打完之後三個 ROM 應該係（方便對數）：

| 語言 | 檔案 | CRC32 | SHA256 | SNES 校驗碼 |
|---|---|---|---|---|
| 繁體 TC v1.8 | `kingyo_tc.sfc` | `ac755f44` | `c7240fa5b254f5ad312c04a904f730d18a80ec726227f90a5dd4257fae7a9bfd` | `0x9CE1` |
| 简体 SC v1.3 | `kingyo_sc.sfc` | `75e0af0e` | `02b4bf891de72148623c9c1e2e09222aa2b8455927d6078d50353b9f549be9c7` | `0x4321` |
| 粵語 HK v1.3 | `kingyo_hk.sfc` | `1b2822ea` | `149a2746b618af6dec83f82859851523a10fe7b18c1593646d96eaa3d57e7ca9` | `0xCAA8` |

> ⚠️ 呢三個補丁都要打落 **4MB 擴容版** ROM（2MB 原版 + 2MB 0x00）。
> 直接用一般 patch 工具打落 2MB 檔會出唔到 4MB，checksum 會唔對。

## 3. 三語選擇器 / Language picker

- Windows 版喺 framework 啟動前彈出一個原生 Win32 視窗，列出
  繁體中文 / 简体中文 / 粵語（香港）。
- 揀完會寫低 `lang.cfg`（exe 隔籬），下次直接入遊戲。
- 想再彈出嚟：`KingyoChuuihouSNESRecomp.exe --lang`
- 直接指定 ROM（略過選擇器）：`KingyoChuuihouSNESRecomp.exe path\to\kingyo_sc.sfc`
- Linux/macOS 版冇呢個 picker（framework 自己嘅 ROM 解析照跑）。

## 4. 4 人 netplay

- 引擎：recomp-net delay-sync（預設）+ rollback（`SNES_NET_MODE=rollback`）
- 4 個席位：2 個 controller port + 1 個 Super Multitap（預設 `SNES_MULTITAP=port1`）
- 啟動器入面揀 Netplay：一個做 host，其餘人 join（輸入 host IP）
- 大家要用同一個 build version（`VERSION` 檔）同**同一個語言版本**嘅
  ROM（SHA256 相同），否則 checksum mismatch

## 5. 由 source 自己 build

框架（`snesrecomp/`）係 vendored 嘅，**唔會** commit 落本 repo。步驟：

```bash
git clone <this repo> && cd kingyo-recomp

# 1) 攞 framework（pin 咗嘅 revision 見 framework_pins.txt）
git clone https://github.com/RetroPortingToolKit/snesrecomp snesrecomp
git -C snesrecomp checkout 22c01ef12cc94767451d0b218e4fc341bc19043e

# 2) ⚠️ 一定要套呢個 framework patch，否則 build 出嚟嘅 exe
#    開機播完 logo 就會死機（原因見 docs/HANG_DIAGNOSIS.md）
git -C snesrecomp apply "$PWD/patches/framework/rdnmi_vblank_poll_fix.patch"

# 3) 生成 recompiled code（src/gen 由 ROM 生成，唔會 commit）
bash tools/regen.sh --rom /path/to/kingyo_tc.sfc

# 4) Build
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release && cmake --build build -j
# Windows x64 交叉編譯
cmake -S . -B build-win64 \
      -DCMAKE_TOOLCHAIN_FILE=cmake/mingw-w64-x86_64.cmake \
      -DCMAKE_BUILD_TYPE=Release
cmake --build build-win64 -j
```

`src/gen/` 係由 ROM 生成嘅，所以唔會 commit；每位開發者自己由
自己嘅 ROM 生成。三個漢化版本共用同一份 recompiled 程式碼（補丁只改
資料 / 新增 bank），所以一支 exe 食三種 ROM。

## 6. 授權 / Licence

移植同打包：**Ashley Yan (PSPNDSGBASP)** — **CC BY-NC-SA 4.0**
（BY 署名 / NC 非商用 / SA 相同方式共享）。

原作：《金魚注意報！飛出吧！遊戲學園》Jaleco (1994)，
角色 猫部ねこ，發行 講談社 / テレビ朝日 / 東映動画。
漢化補丁 TC v1.8 / SC v1.3 / HK v1.3 為原漢化組作品，以 IPS 形式隨包附上。
本版由 **Ashley Yan** 修正「預習模式字款走位」問題後重新打包（TC v1.5 → v1.8、SC v1.0 → v1.3、HK v1.0 → v1.3）。

本 repo 不包含任何 ROM 內容。
