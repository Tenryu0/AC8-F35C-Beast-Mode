# Engineering notes / 工程记录

The F-35C project keeps hangar display meshes, in-flight skeletal meshes, and weapon behavior separate. The SP3 retrofit retains the F-35C’s upper pylon and uses F/A-18E-derived in-game lower hardware. This project does not replace the global weapon assets.

**RC2 failure and RC4 repair.** RC2 split the hangar launch rails into two material sections but failed to keep the per-section sampling metadata in step. RC4 restores the missing record for each affected LOD in the SWP3, SWP5 and SWP6 hangar static meshes and updates the serialized locations that follow. No flight meshes, weapon stats, layout positions, or gameplay payloads were changed relative to the matching RC2 packages. An earlier stock-rack diagnostic package isolated the issue but is not the released build.

The RC4 packages passed static layout, asset round-trip, container integrity and ZIP CRC checks; actual container totals were 16 / 24 / 27 chunks including headers (A / B / B Unlock Fix). The project owner subsequently confirmed all three in game. The release is byte-identical to those three ZIPs.

`python tools/verify_release.py /path/to/download.zip` independently checks an accepted archive against the manifest and its exact ZIP layout. The public tree is not a standalone engine-asset build kit; the full local engineering project requires inputs not bundled here. Historical candidates, caches and personal logs are excluded.

RC4 修理机库静态网格中与分段对应的序列化记录；实战网格、武器数据和布局不变。原版挂架诊断包只是排查用，不是本次发行版。
