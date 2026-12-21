# F-35C Beast Mode

An unofficial F-35C armament overhaul for the offline single-player campaign of *ACE COMBAT 8: WINGS OF THEVE*. It gives the aircraft two distinct loadouts, with custom twin rails for SP3 while retaining the F-35C airframe and upper mounting stations. This is an in-game design, not a representation of certified real-world loadouts.

[简体中文](README.zh-CN.md) · [v1.0.0 downloads](https://github.com/Tenryu0/AC8-F35C-Beast-Mode/releases/tag/v1.0.0) · [Changelog](CHANGELOG.md) · [Engineering notes](docs/ENGINEERING.md) · [Checksums](SHA256SUMS.txt)

## Choose one package

Campaign ammunition: single-equipped / secondary-equipped.

| Package / 版本 | SP1 | SP2 | SP3 |
|---|---|---|---|
| [A](https://github.com/Tenryu0/AC8-F35C-Beast-Mode/releases/download/v1.0.0/AC8_F35C_Beast_Mode_A_Twin_Hangar_RC4_Build27079173_offline-test.zip) | LACM 20/10 | 2AAM 30/14 | QAAM 24/10 |
| [B](https://github.com/Tenryu0/AC8-F35C-Beast-Mode/releases/download/v1.0.0/AC8_F35C_Beast_Mode_B_Twin_Hangar_RC4_Build27079173_offline-test.zip) | SOD 26/14 | SASM 20/10 | 6AAM 30/18 |
| [B Unlock Fix](https://github.com/Tenryu0/AC8-F35C-Beast-Mode/releases/download/v1.0.0/AC8_F35C_Beast_Mode_B_Unlock_Fix_Twin_Hangar_RC4_Build27079173_offline-test.zip) | SASM 20/10 | SOD 26/14 | 6AAM 30/18 |

**A** preserves LACM, uses the F-16C’s 2AAM and the F/A-18E’s QAAM. **B** gives the F-35C SOD, SASM and 6AAM with in-game US aircraft assets. The SP3 combinations use F/A-18E-derived twin LAU-115/LAU-127 visual assemblies, with no center missile, on the original F-35C mounting layout.

## Install or upgrade

1. Use an already working compatible [UE4SS runtime](https://github.com/UE4SS-RE/RE-UE4SS/releases) and AC8 IoStoreLoaderMod. Neither dependency is bundled.
2. Close the game. Move any older F-35C Beast Mode folder or overlapping F-35C weapon mod out of the loader. Use **one** version only.
3. Extract the single folder from the chosen ZIP to `<ACE COMBAT 8>/Game/Binaries/Win64/ue4ss/Mods/IoStoreLoaderMod/`. Keep the matching `.pak`, `.utoc` and `.ucas` directly inside the extracted folder. No extra nesting and no replacement of base game files.
4. To uninstall or change variants, close the game and move that one folder out of the loader. Without other F-35C overrides, the stock loadout returns. In-game purchases are not reverted.

**Optional B purchase bridge:** If SOD is locked in SP1 and cannot be purchased with B installed, exit and remove B. Install **B Unlock Fix** by itself. In the same campaign save, purchase SOD from SP2 through the normal game UI if offered. Let the game save, exit, remove the Fix, and reinstall B. Confirm SOD in SP1. Not for A; it does not edit saves or grant items for free.

All three RC4 archives were accepted in-game by the project owner on **Steam Build 27079173**. The original ZIP filenames include `offline-test`; the release uses those accepted bytes unchanged. Other builds and multiplayer are not supported.

## License scope

[MIT + NO CLAUDE (MITNC-1.0)](LICENSE-MITNC) applies to new original contributions solely owned by Tenryu0 introduced after commit `3c1ebac3d307dddd86dc5350e4c0e0df9daedfa4`. Section 2 excludes Anthropic and other defined parties while preserving independent users’ choice of tools for their own purposes. Prior versions, upstream code, third-party contributions and game assets retain their existing terms.
