# F-35C 野兽模式挂载

《皇牌空战8》离线单人战役的 F-35C 武装 MOD。提供 A、B 两套配置，在原 F-35C 上层挂架和安装位置基础上增加 SP3 双联导轨。仅是游戏内设计，不代表真实飞机挂载认证。

[English](README.md) · [v1.0.1 下载](https://github.com/Tenryu0/AC8-F35C-Beast-Mode/releases/tag/v1.0.1) · [变更记录](CHANGELOG.md) · [工程记录](docs/ENGINEERING.md) · [SHA-256](SHA256SUMS.txt)

## 三选一，不可叠装

括号含义：战役单挂／副装弹量。

| Package / 版本 | SP1 | SP2 | SP3 | F-35C 僚机 |
|---|---|---|---|---|
| [A (v1.0.1)](https://github.com/Tenryu0/AC8-F35C-Beast-Mode/releases/download/v1.0.1/AC8_F35C_Beast_Mode_A_Wingmen_Fix_RC5_Build27524536_offline-test.zip) | LACM 20/10 | 2AAM 30/14 | QAAM 24/10 | 2AAM + QAAM |
| [B (v1.0.1)](https://github.com/Tenryu0/AC8-F35C-Beast-Mode/releases/download/v1.0.1/AC8_F35C_Beast_Mode_B_Wingmen_Fix_RC5_Build27524536_offline-test.zip) | SOD 26/14 | SASM 20/10 | 6AAM 30/18 | SASM + 6AAM |
| [B Unlock Fix (v1.0.0)](https://github.com/Tenryu0/AC8-F35C-Beast-Mode/releases/download/v1.0.0/AC8_F35C_Beast_Mode_B_Unlock_Fix_Twin_Hangar_RC4_Build27079173_offline-test.zip) | SASM 20/10 | SOD 26/14 | 6AAM 30/18 | 临时购买过渡 |

**A** 保留 LACM，采用 F-16C 的 2AAM 和 F/A-18E 的 QAAM。**B** 采用游戏内美系资产，提供 SOD、SASM 和 6AAM。SP3 使用源自 F/A-18E 的 LAU-115／LAU-127 双联外观，每站两条导轨，中间不挂弹。F-35C 僚机按原版 `(SP2, SP3)` 规则在机库、编队及实战中同步显示并挂载对应武装。

## 安装、升级与卸载

1. 需要已能正常工作的兼容 [UE4SS](https://github.com/UE4SS-RE/RE-UE4SS/releases) 和适用于 AC8 的 IoStoreLoaderMod，包内不附带。
2. 退出游戏。先把此前任一 F-35C Beast Mode 版本（含 v1.0.0 RC4），或覆盖同机型的武装 MOD 移出加载目录。
3. 将选定 ZIP 内的唯一文件夹放至 `<ACE COMBAT 8>/Game/Binaries/Win64/ue4ss/Mods/IoStoreLoaderMod/`。同名的 `.pak`、`.utoc`、`.ucas` 三件套直接在该文件夹下，别多套一层。无需替换原版文件。
4. 卸载／切换时退出游戏并移出本 MOD 的文件夹。没有其他同机体覆盖时恢复原版配置，已经正常购买的内容不会回退。

**兼容性说明：** v1.0.1 仅修改了 34 机共享表 `DT_WingmanAircraft` 中第 `6010` 行（`f35c`）的 2 个字节，其余 33 机零改动；但请勿与其他覆盖 `DT_WingmanAircraft` 的僚机 MOD 叠装。

**B Unlock Fix 只用于 B（沿用 v1.0.0 原包，未改动）。** 若 B 的 SP1 SOD 锁住且无法购买，退出，移出 B，只装 Fix。在同一战役存档中，若游戏提供购买选项，正常在 SP2 买下 SOD。等存档完成，退出游戏、移出 Fix，换回 B v1.0.1，确认 SP1 SOD 可用。它不是免费解锁或存档修改器。

两份 v1.0.1 RC5 均已由作者在 **Steam Build 27524536** 实机验收。附件保留带 `offline-test` 字样的原文件名，未重新压缩。只支持离线单人战役。
