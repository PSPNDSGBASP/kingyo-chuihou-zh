《金魚注意報！飛出吧！遊戲學園》(Kingyo Chuuihou! Tobidase! Game Gakuen)
Windows x64 移植版（繁 / 簡 / 粵 三語）— 免 ROM 版

=====================================================================
1. 呢個係咩
=====================================================================
呢個係 1994 年 Jaleco 嘅 SNES 遊戲《金魚注意報！飛出吧！遊戲學園》
（Kingyo Chuuihou! Tobidase! Game Gakuen）嘅 Windows x64 原生移植版，
支援繁體中文、简体中文、粵語（香港）三種漢化版本，開機時揀，
並且支援 4 人 netplay（連線對戰）。

移植基於 snesrecomp 靜態重編譯框架：整台遊戲機（包括 65c816 CPU、
PPU、DMA、音效）喺 PC 上重新編譯 / 模擬，唔係逐幀錄影，
所以反應時間同原機一樣。

★ 一個 EXE 食三種 ROM：呢個係 runtime 載入玩家 ROM 嘅 LLE 版本，
  所以同一支 KingyoChuuihouSNESRecomp.exe 可以玩三個漢化版本，
  開機嗰陣用語言選擇器揀就得。

漢化本身係 ROM 層面嘅 IPS 補丁。補丁內含中文點陣字型同改寫過嘅
65c816 程式，所以譯文係真係由 ROM 自己畫出嚟。

⚠️ 本包【唔包含任何 ROM 檔案】。你必須自己準備一份合法擁有嘅
   日文原版 ROM，再自行打補丁。補丁工具同 IPS 補丁本身係隨包附上。

=====================================================================
2. 內容物
=====================================================================
KingyoChuuihouSNESRecomp.exe   主程式（Windows x64，無需安裝）
assets/                         啟動器圖像 / 字型資產
config.ini                      畫面 / 聲音 / 快捷鍵設定
keybinds.ini                    手掣按鍵設定
mods/                           Mod 載入器目錄（暫時冇嘢）
roms/                           【故意留空】放打好補丁嘅 ROM
patches/                        漢化 IPS 補丁 + 打補丁工具（唔使第三方軟件）
  Kingyo_TC_v1.5.ips             繁體中文補丁 v1.5（IPS 格式）
  Kingyo_SC_v1.0.ips             简体中文補丁 v1.0（IPS 格式）
  Kingyo_HK_v1.0.ips             粵語（香港）補丁 v1.0（IPS 格式）
  ips_tool.py                    打補丁工具（無任何 dependency，python3 就行）
  打補丁.bat                     一鍵打補丁（Windows，需要 Python 3，可揀語言）
  IPS格式說明.txt                補丁格式 + 點樣打
screenshots/                    遊戲截圖
開始遊戲.bat                     開始遊戲
README_ZH.txt                    本文件

=====================================================================
3. 開始玩（三步）
=====================================================================
第一步：準備乾淨日文原版 ROM
  檔名建議：Kingyo Chuuihou! Tobidase! Game Gakuen (Japan).sfc
  一定要係【無檔頭 headerless】嘅 2MB 版本，先校驗得過：
    大小      2,097,152 bytes (2.00 MB)
    對映      HiROM（無 512 bytes 拷貝檔頭）
    CRC32     c819109c
    MD5       36a901ef2e35b960bd475de115f87e98
    SHA256    3d216694c4752c8da6600c7a896b88881297c240815e7577b40d11779a16defc
    SNES 校驗碼  0xED93（complement 0x126C）
  如果你手上係 .smc 有檔頭版本或者唔同 dump，CRC32 會對唔上。

第二步：打補丁（自動擴容到 4MB）
  三種語言各有自己嘅 IPS，同一個原版 ROM 打唔同一個補丁就得。
  方法 A（推薦，唔使裝任何 patch 工具）：
    雙擊 patches\打補丁.bat，跟畫面指示揀語言（1 / 2 / 3）再輸入原版 ROM 路徑。
    （需要 Windows 裝咗 Python 3；冇 Python 就用方法 B）
  方法 B（command line，需要 Python 3）：
    cd patches
    python3 ips_tool.py apply "D:\path\to\base.sfc" Kingyo_TC_v1.5.ips ^
        "..\roms\kingyo_tc.sfc"
    （簡體：Kingyo_SC_v1.0.ips → ..\roms\kingyo_sc.sfc）
    （粵語：Kingyo_HK_v1.0.ips → ..\roms\kingyo_hk.sfc）
  工具會自動：
    1) 驗原版 CRC32
    2) 由 2MB 擴容到 4MB（新增嗰 2MB 補 0x00）
    3) 套用 IPS
    4) 列出輸出檔嘅 CRC32 / SHA256 / SNES checksum

  打完之後，三個漢化版本嘅 ROM 應該係（方便你對數）：
    繁體 TC v1.5  roms\kingyo_tc.sfc
      大小 4,194,304 bytes / CRC32 bb4978ab
      SHA256 3e4a7f97a9b3534913c6c88f4c1f6cac16bbb28f1934c6f5c589eccb2bfe6ecb
      SNES 校驗碼 0x9CE1（complement 0x631E）
    简体 SC v1.0  roms\kingyo_sc.sfc
      大小 4,194,304 bytes / CRC32 10631149
      SHA256 53f17634fda0abfc67407732890005f4b3032602e2604250a23be3fdae94dbc5
      SNES 校驗碼 0x4321（complement 0xBCDE）
    粵語 HK v1.0  roms\kingyo_hk.sfc
      大小 4,194,304 bytes / CRC32 036a0192
      SHA256 4fc6223c45a573f346b70bbc52cedac08e5768da31723227d47a65a7fa4a493b
      SNES 校驗碼 0xCAA8（complement 0x3557）
  ⚠️ 一定要用工具（或者按 patches\IPS格式說明.txt 手動擴容），
     直接用 patch 工具打落 2MB 檔會出唔到 4MB，checksum 會唔對。

第三步：開始遊戲
  將打好補丁嘅 ROM 放入 roms\ 資料夾（檔名要係 kingyo_tc.sfc /
  kingyo_sc.sfc / kingyo_hk.sfc），然後雙擊 開始遊戲.bat。
  開機時會彈出【語言選擇器】：揀繁體中文 / 简体中文 / 粵語（香港），
  按「開始遊戲」。揀過一次會記住（lang.cfg），下次直接入遊戲；
  想再揀就喺 command line 加 --lang：KingyoChuuihouSNESRecomp.exe --lang
  之後仲會經過啟動器（Launcher）：可以揀 ROM、調畫面 / 聲音 / 手掣設定。
  語言選擇器會自動驗 ROM SHA256，唔啱會叫你返去重新打補丁。

=====================================================================
4. 4 人 netplay（連線對戰）
=====================================================================
呢個版本專門為 4 人 netplay 打包：
  - 引擎：recomp-net delay-sync（預設）+ rollback（可選）
  - 4 個席位（2 個 controller port + 1 個 Super Multitap）
  - 配對需要大家用同一個 build version（VERSION 檔案）
  - ⚠️ 所有人必須用同一個語言版本嘅 ROM（SHA256 相同），
    唔同語言／版本對戰會 checksum mismatch。

點樣開：
  1. 所有人用同一個版本嘅 EXE，ROM 亦要一樣（SHA256 相同）
  2. 啟動器入面揀 Netplay / 線上對戰
  3. 一個做 host（開房），其他人 join（輸入 host 嘅 IP）
  4. 房間入面揀好玩家數（最多 4 人）同開始

選項：
  - 預設用 delay-sync（網絡唔好都玩得順）
  - 想用 rollback：環境變數 SNES_NET_MODE=rollback
  - 4 人需要 Super Multitap；預設已經開（SNES_MULTITAP=port1），
    想改可以用 SNES_MULTITAP=port1|port2|both|off
  - 4 個席位用第 3、4 個手掣；遊戲內對應第 3、4 個玩家

=====================================================================
5. 已知問題 / 未驗證項（老實寫）
=====================================================================
  - 三個 IPS 補丁本身由補丁作者測試過。本移植版對三語嘅驗證限於：
    三個 patched ROM 都要被同一支 EXE 接受並正常啟動（已驗證 60fps
    穩定跑起）。未做逐語言嘅完整流程（故事結局、全部小遊戲）逐格驗收。
  - 語言選擇器係 Win32 原生視窗，只喺 Windows 版出現；Linux/Mac 版
    會直接用框架本身嘅 ROM 解析（唔會彈選擇器）。
  - 部分畫面（標題 logo 同版權署名）本身保留咗日文，
    呢個係原補丁作者嘅選擇，唔係移植版漏做。
  - Netplay 只做過本機編譯同框架層測試，未做跨機器實機對戰驗收。
  - 4 人 multitap 嘅第 3、4 席位未做實機手掣驗收。

=====================================================================
6. 授權 / 署名
=====================================================================
  移植同打包：Ashley Yan (PSPNDSGBASP)
  授權：CC BY-NC-SA 4.0
    BY   = 要署名（作者 / 移植者）
    NC   = 非商用
    SA   = 相同方式共享
  完整條文：https://creativecommons.org/licenses/by-nc-sa/4.0/

  原作：
    《金魚注意報！飛出吧！遊戲學園》
    開發：Jaleco / ジャレコ（1994）
    內部標題：ｷﾝｷﾞｮﾁｭｳｲﾎｳ! ﾄﾋﾞﾀﾞｾ
    角色：猫部ねこ（culptor）
    發行：講談社 / テレビ朝日 / 東映動画

  漢化補丁 TC v1.5 / SC v1.0 / HK v1.0：原漢化組作品（IPS 格式），隨包附上。
  移植框架：snesrecomp (RetroPortingToolKit) + recomp-ui，GPL/MIT 見各專案。

  ⚠️ 本包唔包含任何 ROM 內容。玩家必須自己合法擁有原版 ROM。
