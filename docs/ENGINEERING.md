# Engineering notes / 工程记录

The F-35C project keeps hangar display meshes, in-flight skeletal meshes, and weapon behavior separate. The SP3 retrofit retains the F-35C’s upper pylon and uses F/A-18E-derived in-game lower hardware. This project does not replace the global weapon assets.

**v1.0.1 (RC5) wingmen armaments fix.** In v1.0.0 (RC4), replacing both of the stock F-35C wingman weapons (`13 = HCAA`, `9 = 8AGM`) in `DT_PlayerParameter_PP0006_f35c` caused `ALiveDisplayPlane::SetEquippedWeapons` to evaluate a zero equipment bitmask when displaying an F-35C wingman in Hangar/Squadron menus (where `DT_WingmanAircraft` row `6010` still referenced `(13, 9)`), triggering an early return in `ALiveDisplayPlane::UpdateEquipment` after clearing all pylons and weapons. Separately, in-flight F-35C wingmen (`BP_WOP1006_f35c`) switch `SpecialWeaponPylonMesh1` to `SM_PP0006_f35c_SWP5` (converted in RC4 to 8 twin-rail sockets `SOC_Swp_3001..3008`) once Wingman SP2 is unlocked, so keeping the stock 12-slot 8AGM blueprint caused both a loadout mismatch and modulo-8 socket wrap-around.

RC5 adds two targeted packages on top of the byte-identical RC4 payloads (verified unchanged across Steam Build 27079173 -> 27524536):
- `DT_WingmanAircraft`: edits only 2 bytes in row `6010` (`f35c`, file offsets `8443..8444`) to match stock `(SP2, SP3)` wingman slot pairing (`A: (3, 21)`, `B: (24, 6)`), leaving all other 33 aircraft untouched.
- `BP_WOP1006_f35c`: rebinds the 20 NPC weapon imports to `BP_wp_2aam_a0` + `BP_wp_qaam_a0` (A) or `BP_wp_sasm_a0` + `BP_wp_6aam_a0` (B), updates `LauncherCommon` slot count `12 -> 8` and multi-lock count (`8 -> 1` for A, `8 -> 6` for B), and aligns `AIControlWingman` multi-lock state.

Container totals for v1.0.1 RC5 are 18 chunks (A) and 26 chunks (B) including headers, both 16-byte aligned and verified via `retoc verify`, full chunk readback, Hangar bitmask simulation, socket 1:1 checks, ZIP CRC, and deterministic rebuild. Both archives were accepted in-game by the project owner on Steam Build 27524536.

**v1.0.0 (RC4) hangar crash repair.** RC2 split the hangar launch rails into two material sections but failed to keep the per-section sampling metadata in step. RC4 restored the missing record for each affected LOD in the SWP3, SWP5 and SWP6 hangar static meshes and updated the serialized locations that follow. No flight meshes, weapon stats, layout positions, or gameplay payloads were changed relative to the matching RC2 packages.

`python tools/verify_release.py /path/to/download.zip` independently checks an accepted archive against the manifest and its exact ZIP layout. The public tree is not a standalone engine-asset build kit; the full local engineering project requires inputs not bundled here. Historical candidates, caches and personal logs are excluded.

v1.0.1 (RC5) 仅在逐字节保留 RC4 玩家载荷的基础上，修正 `DT_WingmanAircraft` 中 F-35C 的 2 字节武器 ID（其余 33 机不动）并同步实战 F-35C 僚机蓝图 `BP_WOP1006_f35c` 的武器引用与 8 挂点配置。
