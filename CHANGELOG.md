# Changelog / 变更记录

## v1.0.1 · 2026-12-24

- Updates **Configuration A** and **Configuration B** to the owner-accepted RC5 archives on **Steam Build 27524536**.
- Fixes invisible F-35C wingmen armaments in Hangar, Squadron, and in-flight missions:
  - Patches only the 2 weapon-ID bytes for row `6010` (`f35c`) in `DT_WingmanAircraft` (`A: 2AAM + QAAM`, `B: SASM + 6AAM`), resolving the zero-mask hide bug in `ALiveDisplayPlane::SetEquippedWeapons` without touching the other 33 aircraft.
  - Syncs `BP_WOP1006_f35c` in-flight NPC weapon references and updates `LauncherCommon` SP2 slot count (`12 -> 8`) to align 1:1 with the 8 twin LAU-115/LAU-127 sockets on `SM_PP0006_f35c_SWP5`.
- Preserves all v1.0.0 RC4 player payloads byte-for-byte unchanged.
- **B Unlock Fix** is unchanged and continues to use the v1.0.0 archive.

修复 A / B 两套正式版中 F-35C 僚机在机库、编队及实战中武装不可见的问题（实机验收于 Steam Build 27524536）；玩家侧 RC4 载荷逐字节不变，B Unlock Fix 沿用 v1.0.0 原包。

## v1.0.0 · 2026-12-20

- First public release, based on the three owner-accepted RC4 archives.
- Fixes the hangar-load crash in A, B and the optional B Unlock Fix.
- Retains each package’s twin-rail appearance, weapon settings and flight payloads from its matching RC2. Only the affected hangar mesh serialization changed.
- Older experiments and the stock-rack diagnostic package are not part of this release.

首次正式发布。修复三版进入机库崩溃，保留双联外观与武器配置；旧候选和诊断包不随行。
