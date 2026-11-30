# 問題 A 診斷報告：開機後死機（全黑、輸入無反應）

狀態：**已定位根因並修好**（Linux + Windows/wine 均驗證通過）。

## 症狀

recomp build（Linux 同 Windows x64）播完 JALECO / 東映 logo 之後全黑，
frame dump 顯示 WRAM 由 frame 400 到 1200 md5 完全一樣 → CPU 真係停咗，
輸入（start / a / 長按）完全無反應。

## 根因（唔係 4MB ROM 映射問題）

用 `SNESRECOMP_INTERP_PCTRACE` 捉到死機位置：

```
pc=80:E1FA  LDA $4210   ; RDNMI (bit7 = vblank NMI 旗標)
pc=80:E1FD  BPL $E1FA   ; 旗標未 set 就繼續等
```

即遊戲主迴圈喺一個「等 vblank NMI 旗標」嘅 poll loop（$80:E1F2 係
WaitForNMI 副程式，被 18 處 JSR 呼叫）。**CPU 就係卡喺呢個 loop 度。**

逐個 `$4210` read 加診斷（`[r4210] v=... rdnmi=...`）證實：
**遊戲讀 `$4210` 永遠讀到 bit7=0**，所以永遠等唔到，無限 spin。

### 為何讀唔到旗標

`beam_frame_driver` 每個 field 係 `[V=225, V=225)`，而 RDNMI 旗標由 beam
喺 `V=225` latch、喺 `V=0` 清除。host 喺 field 開頭（V=225）就派 vblank
NMI 俾遊戲；遊戲嘅 NMI handler 一開頭就 `LDA $4210` 去 acknowledge →
**即刻清走個旗標**。之後主迴圈先至行到去 poll，已經係 0。

原本 field 啱啱好 cut 喺 V=225，所以 guest 喺旗標 latch 嗰一刻就被叫停；
下一個 field 嘅 NMI handler 又喺 guest poll 之前清咗旗標 →
poll 永遠見唔到 set 嘅旗標 → 死鎖。

對照：同框架嘅 Motteke 冇事，因為佢**冇**用 `LDA $4210 / BPL` 呢種
vblank poll（佢用 $4212 HVBJOY）。Kingyo 係本 workspace 第一個用
RDNMI poll 做 vblank 等待嘅遊戲。

> 補充：同一個 loop 喺 JP 原版 ROM 一字不差（0xE000-0xE300 完全一致），
> 即係死機同補丁完全無關，係框架 / frame model 問題。

## 修法

`snesrecomp/runner/src/beam_frame_driver.c`：field 邊界由 V=225 延伸到
V=225+slack（預設 8 條 scanline，仍在 vblank 內，vblank 有 37 行）。

咁樣 CPU 半邊會行入 vblank 8 行，主迴圈嘅 `$4210` poll 就有一段
vblank 窗口讀到 beam latch 嘅旗標（同真機一樣：讀嗰條指令會先完成，
CPU 先至 sample NMI）。旗標讀到 → 跳出 loop → 遊戲繼續。

可用 `SNESRECOMP_FRAME_EXTRA_LINES=N` 覆寫 slack（0 = 舊行為）。

## 驗證

- Linux build：frame dump 顯示 WRAM **每 frame 都變**（851 frame = 851 個
  distinct state），畫面正常、有中文、可推進到角色選擇 / 對白。
- Windows x64 exe 喺 wine 下跑足 10,270 frame 完整劇本，正常退出。
- 對照：未修之前同一個 exe 一開機就卡死。

## 已知未驗證項

- slack=8 係經驗值；理論上 1-2 行就夠（poll 每行讀約 30 次），但留 8 行
  保險。未做大規模跨遊戲回歸（本 checkout 只服務 kingyo-recomp）。
- 冇逐格同真機 / bsnes 對比 frame timing。
- 4MB HiROM 映射本身冇問題（cart_getRomPtr 對 bank $C0+ 計法正確），
  補丁喺 0x200000+ 嘅新程式碼讀得到。
