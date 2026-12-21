# F-35C 野兽模式挂载

《皇牌空战8》离线单人战役的 F-35C 武装 MOD。提供 A、B 两套配置，在原 F-35C 上层挂架和安装位置基础上增加 SP3 双联导轨。仅是游戏内设计，不代表真实飞机挂载认证。

[English](README.md) · [v1.0.0 下载](https://github.com/Tenryu0/AC8-F35C-Beast-Mode/releases/tag/v1.0.0) · [变更记录](CHANGELOG.md) · [工程记录](docs/ENGINEERING.md) · [SHA-256](SHA256SUMS.txt)

## 三选一，不可叠装

括号含义：战役单挂／副装弹量。

| Package / 版本 | SP1 | SP2 | SP3 |
|---|---|---|---|
| [A](https://github.com/Tenryu0/AC8-F35C-Beast-Mode/releases/download/v1.0.0/AC8_F35C_Beast_Mode_A_Twin_Hangar_RC4_Build27079173_offline-test.zip) | LACM 20/10 | 2AAM 30/14 | QAAM 24/10 |
| [B](https://github.com/Tenryu0/AC8-F35C-Beast-Mode/releases/download/v1.0.0/AC8_F35C_Beast_Mode_B_Twin_Hangar_RC4_Build27079173_offline-test.zip) | SOD 26/14 | SASM 20/10 | 6AAM 30/18 |
| [B Unlock Fix](https://github.com/Tenryu0/AC8-F35C-Beast-Mode/releases/download/v1.0.0/AC8_F35C_Beast_Mode_B_Unlock_Fix_Twin_Hangar_RC4_Build27079173_offline-test.zip) | SASM 20/10 | SOD 26/14 | 6AAM 30/18 |

**A** 保留 LACM，采用 F-16C 的 2AAM 和 F/A-18E 的 QAAM。**B** 采用游戏内美系资产，提供 SOD、SASM 和 6AAM。SP3 使用源自 F/A-18E 的 LAU-115／LAU-127 双联外观，每站两条导轨，中间不挂弹。

## 安装、升级与卸载

1. 需要已能正常工作的兼容 [UE4SS](https://github.com/UE4SS-RE/RE-UE4SS/releases) 和适用于 AC8 的 IoStoreLoaderMod，包内不附带。
2. 退出游戏。先把此前任一 F-35C Beast Mode 版本，或覆盖同机型的武装 MOD 移出加载目录。
3. 将选定 ZIP 内的唯一文件夹放至 `<ACE COMBAT 8>/Game/Binaries/Win64/ue4ss/Mods/IoStoreLoaderMod/`。同名的 `.pak`、`.utoc`、`.ucas` 三件套直接在该文件夹下，别多套一层。无需替换原版文件。
4. 卸载／切换时退出游戏并移出本 MOD 的文件夹。没有其他同机体覆盖时恢复原版配置，已经正常购买的内容不会回退。

**B Unlock Fix 只用于 B。** 若 B 的 SP1 SOD 锁住且无法购买，退出，移出 B，只装 Fix。在同一战役存档中，若游戏提供购买选项，正常在 SP2 买下 SOD。等存档完成，退出游戏、移出 Fix，换回 B，确认 SP1 SOD 可用。它不是免费解锁或存档修改器。

三份 RC4 均已由作者在 **Steam Build 27079173** 实机验收。附件保留带 `offline-test` 字样的原文件名，未重新压缩。只支持离线单人战役。

## 许可范围

以提交 `3c1ebac3d307dddd86dc5350e4c0e0df9daedfa4` 为界，此后由 Tenryu0 新增且独立享有版权的原创内容适用 [MIT + NO CLAUDE (MITNC-1.0)](LICENSE-MITNC)。第 2 条排除 Anthropic 等指定主体，并保留独立用户为自身目的选择工具的权利。此前版本、上游代码、第三方贡献、游戏资源及其原有授权保持不变。
