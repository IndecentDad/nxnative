# NXNative Project Status

## Ocarina of Time mobile experiment

- The isolated `feature/oot-mobile-optimization` branch starts at published customized main `c268e717`. The rollback reference is `rollback/pre-oot-mobile-optimization-c268e717`. The playable December 6 IPA and its matching GameData are the comparison pair.
- Scope is iOS title `0400486024DEC000` update `v131072` (profile version 1.1.1). The branch adds 40 FPS for the verified build, opt-in thread budgeting and bounded prewarm, and recognizes the VR terminal upscalers. [Source comparison, build paths, A/B procedure and rollback](oot-mobile-optimization.md).
- The feature worktree at `F:/NXNative/1_Development/Worktrees/oot-mobile-optimization` is linked to `F:/NXNativeWindows`. The Windows build verifies and reuses the existing RomFS. It expects shader chain `c1a21333f502` and needs matching GameData.
- The original Windows build resumed without duplication and completed on `f85f9f2a34f8`: all 42,847 shaders compiled, then IPA and matching GameData passed structure, metadata, CRC, and SHA-256 checks. Artifacts are in `/volume1/Media/iOS/Zelda Ocarina of Time/Mobile Optimization/f85f9f2a34f8/`. The prior playable pair remains in place. Device validation is pending; `origin/main` remains `c268e717`.

## Current architecture

- Canonical repository: https://github.com/IndecentDad/nxnative. Customized main is the only permanent branch and GitHub default. Integrate reviewed upstream/main changes into main.
- Windows host: ssh nxwindows. The primary checkout is F:/NXNativeWindows and shares its Git data with the linked worktrees. Preserve its existing local game changes.
- Active Windows source worktree: F:/NXNative/1_Development/Worktrees/celeste-upstream-sync, branch codex/disco-upstream-sync at 9b440954; customized origin/main includes upstream/main 806fabe1. The D: primary checkout and existing game worktrees remain untouched.
- Permanent NXNative development root and extracted SDKs: F:\NXNative\1_Development. Celeste ROMs, build data, shader caches, logs, and outputs remain under F:\NXNative\Celeste.
- Original game archives remain on D:. The Celeste build and all game-specific artifacts stay in F:\NXNative\Celeste; other per-title workspaces retain their established paths.

## Upstream and cleanup ‚Äî 2026-11-06

- Upstream 0c7e88b92b5fdf0dfa0e9496df5652f350f05e20 was merged normally; current origin/main is 6e190eba2a8056925eddaab3324e315bc3c5e1fc. The merge includes 41 commits, including SSBU copy-stride fix cac783a1 and 13.0.5 HTML extraction fix a5c7234e.
- The recovery branch/worktree had no unique commits or source fixes. Dirty files were generated shader/translator outputs and compile intermediates; it is retired without an archive.
- Windows checks: GUI 11 pass/1 optional skip; staging 17 pass; split-data 1 pass; py_compile passes. One shared NSP incremental test expects nx_extract instead of Windows nx_extract.exe; the production wrapper adapts this. pytest is unavailable.

## Toolchain and SSD

- iOS SDK 27.2 (build 24B8118) is at F:\NXNative\1_Development\SDKs\Xcode_27.2\iPhoneOS.sdk and NXW_IOS_SDK defaults to it. SDK 26.5 is preserved as a fallback at F:\NXNative\1_Development\SDKs\Xcode_26.5\iPhoneOS.sdk; its old ignored D: copy was verified and retired.
- win/doctor.py passes from the F: Celeste worktree with SDK 27.2. Shared Python 3.14.5, .NET 10.0.403, LLVM 23.1.4/ld64.lld, Metal 32023.850, Vulkan tools, and other system-wide dependencies remain in their existing C: installations.
- SSBU has 17.6 GB RomFS data and a known 17.5 GB IPA. Allow about 60 GB peak for extracted data, the build's 6 GB image/shader/slack reserve, possible staged input packages, and local IPA transfer; retain 70 GB free.
- F: is a 1 TB NTFS SSD with 151,029,960,704 bytes (140.6 GiB) free after migration and Celeste build. The move recovered 922,161,152 bytes (0.86 GiB) on D:. SDK 27.2 is 243,632,297 bytes; SDK 26.5 is 201,815,781 bytes; Celeste source worktree is 695,013,240 bytes.

## Upstream sync and build review ‚Äî 2026-11-09

- Fetched refs: origin/main `8700b867`, upstream/main `04811a63`; verified 142 fork-only and 96 upstream-only commits. Customized `main` now contains the upstream merge and retains the Windows builder, profiles, shader pipeline, split-data packaging, and fork documentation.
- Windows compatibility updates: include upstream's `pad_switch2_apple.m` in the Windows source collector; make IPA reuse reads work without `os.pread`, avoid Darwin APFS cloning on Windows, and close the old IPA before replacing it. Shader chain header regenerated to `466e38874059`.
- Validation on the Windows PC: `win/doctor.py` passed; builder/staging/split-data suite 30 passed, 1 optional skip; iOS compile check built 267/267 files for Mario Kart World on SDK 26.5; repeated pack-and-replace smoke check passed with executable mode 755. The generic IPA reuse suite is macOS/APFS-specific and is not a Windows pass criterion.
- Before the 2026-11-10 rebuild, OoT's latest canonical IPA was the 2026-11-07 build from customized `main` `03776c36`, upstream baseline `24fe1e5a`; provenance and 42,848 shader libraries were under `F:\Temp\0400486024DEC000`. Upstream movie compute (`c66a36ab`), full-resolution/GPU work (`04419bc2`), depth correctness (`81906931`), pool retirement (`1d377206`), heap reuse (`7f502220`), and pipeline archive fixes (`eed7c429`, `4c3a03af`) were absent from that build and motivated the rebuild below.
- Mario Kart World has a 2026-11-03 v1.8.0 playable IPA build record from workspace `3ca7bc88` (upstream base `df7fa667`). The newer 2026-11-04 diagnostic package on source `57306e0b`, chain `ca3de5a06b0b`, translated 11,603/11,604 shaders; record `078997bf631992c5` failed on instruction `0x481` and its gameplay effect is unknown. Upstream sparse-memory and shader changes (`1110473c`, `75e5ddd8`, `e07cba1c`, `84dea698`) motivated the 2026-11-10 rebuild; slow-motion fix `7d8dcdf8` is not an FPS gain.
- OoT was rebuilt from customized `main` `37ca0937` (upstream baseline `04811a63`), game update v131072 (1.2.0), with shader chain `466e38874059`. The Windows build reused extracted game data and the split shader package, translated 42,848/42,848 shaders, and compiled/reused 42,848 iOS Metal libraries. Translator reported no lost shaders.
- OoT IPA: `/volume1/Media/iOS/Zelda Ocarina of Time/ZeldaOcarinaOfTime.ipa`, 44,251,449 bytes, SHA-256 `88d5dcc0c051d46df64012c129da78bfe9371d28a863dc1410668f4c93868306`. Split-data ZIP: `ZeldaOcarinaOfTime-data.zip`, 32,574,059,430 bytes, SHA-256 `5a3a04bd7bd7091212a37f84cac1715a3a4993ed9edfbfbe6afc5e3007dfd497`; ZIP integrity and transfer hashes passed. iPad gameplay validation is pending.
- Mario Kart World v1.8.0 was rebuilt from customized `main` `37ca0937` (upstream baseline `04811a63`), profile `0400C3F00006E000`, using the Windows builder, SDK 26.5, LLVM 23.1.4, SPIRV-Cross from Vulkan SDK 1.4.363.0, and Metal 32023.850 with `--allow-other-metal`. Current shader chain is `466e38874059`; the exact translator/toolchain and lock are retained under `F:\Temp\0400C3F00006E000\build\tools` for incremental reuse.
- Mario's fresh v0 extraction contains 206,333 files/21.9 GB. Shader split produced 11,603 records; 11,602 translated and generated Metal libraries, one failed with the same unimplemented Ampere instruction `0x481` signature (`...020c0481`) as the 2026-11-04 diagnostic build. The earlier unsupported record therefore remains unresolved. The Metal CAS reused 482 libraries; 15,116 variants compiled. No pipeline archive was generated.
- The profile was derived from the v0 package (display version 1.8.0); its code IDs do not match registered builds, so fixed-address patches were not applied and the build log warns it may run less well. IPA validation passed (ZIP CRC, bundle ID `org.nxnativewindows.0400c3f00006e000`, version 1.8.0); 268/268 iOS sources compiled and linked.
- Mario Kart World IPA: `/volume1/Media/iOS/Mario Kart World/MarioKartWorld-v1.8.0.ipa`, 38,279,683 bytes, SHA-256 `d854aede2ccc4ca79b4b712680c329239e9280caea4a87b7f8fdac3d43abe9e5`. Split-data ZIP: `MarioKartWorld-v1.8.0-data.zip`, 25,412,607,874 bytes, SHA-256 `c7aff72f74986104c7e4df895f7122ec7836f219f4ceac72ce5f3e040987653c`; archive CRC, local copy verification, and transfer hash passed. Superseded generated outputs were removed; per-title F: workspaces/caches remain for reuse. Both new IPAs await device testing; FPS/stability improvement is unverified.

## SSBU build: 2026-11-06

- Built Super Smash Bros. Ultimate base XCI plus update 13.0.5 (v2031616), profile 01006A800016E000, and all 99 supplied DLC packages. No other game versions were validated.
- Reused extraction, module rewrite, and shader split in `F:\\Temp\\NXNative\\SMB\\01006A800016E000\\build`. The full shader stage translated 35,012/35,012 with 0 failures. iOS Metal compiled 24,787 libraries and reused 10,232 from its content cache; no translation losses or unrecognized bindings. Eight c1 reads use the conservative full-buffer fallback.
- Used installed Metal 32023.850 with the authorized `--allow-other-metal`. The upstream `dm/gfx/tools/dmsh_chain.lock` was not changed. A workspace-only `build/tools/windows-toolchain.lock` records the actual rebuilt current-source translator, Windows SPIRV-Cross, and Metal fingerprints; retain the build workspace and set DMSH_TOOLCHAIN_LOCK to that file, with --allow-other-metal, to resume without rebuilding completed shaders.
- Fixed two integration blockers exposed by the build: the Windows packager now accepts upstream's packed NVN shader `.img`, and the missing iOS `aoc_locate` definition was restored so `main.m` compiles. The chain header was regenerated for the current source tree.
- IPA: `F:\\Temp\\NXNative\\SMB\\01006A800016E000\\outputs\\SuperSmashBrosUltimate.ipa` (117,246,877 bytes). Split data: `F:\\Temp\\NXNative\\SMB\\01006A800016E000\\outputs\\SuperSmashBrosUltimate-data` (19,507,038,987 payload bytes), containing RomFS image, shader-library image, and 99 DLC images. IPA ZIP CRC check passed; no game data is embedded in the IPA.
- Ready for device testing after signing/installing the IPA and copying the complete split-data folder into the app's Documents. Rendering/performance with Metal 32023.850 remains unverified on an iPad.

## Ocarina of Time build: 2026-11-06

- Built profile `0400486024DEC000` from the supplied NUP: base v0 plus update v131072 (v1.2.0); no DLC was present. Original NUP remains at `F:\Temp\The Legend of Zelda Ocarina of Time.nup`.
- Used Windows builder on customized main `e17c52f368deebe852a24fb45f317a3918c9a08b`, Metal 32023.850 with authorized `--allow-other-metal`; upstream fetched at `b2d46b86d03f4b03afe11ea61c67cdf00d7a5345`. Upstream shader lock unchanged; build-local fingerprints are in `F:\Temp\0400486024DEC000\build\tools\windows-toolchain.lock`.
- Workspace `F:\Temp\0400486024DEC000`: 42,848/42,848 shaders translated. iOS Metal reused 1,903 libraries and compiled 42,628; zero compile failures, translation losses, undecoded slots, or unknown binding kinds. Variant counts: 9,839 generated, 767 cache hits, 9,072 rebuilt/compiled. 1,683 shadow-input and 22,296 alpha/logic libraries generated without failures. Only benign unused generated MSL function/variable warnings; no unsupported shader instructions reported.
- IPA: 43,988,786 bytes, SHA-256 `DF8D145365450CF6F432202654B5EB0396AF4D6534FE9B2489D3BCA675782659`. Split data payload 33,723,062,460 bytes (RomFS 26,247,576,430; shader image 7,475,485,326; metadata/readme). ZIP: 32,265,085,398 bytes, integrity check passed, SHA-256 `BF828F6A3F6A82C2A892F967DCA1B59D6CD39CAD37B5EEE26C44732CEDA1EF2A`. Windows outputs remain under `F:\Temp\0400486024DEC000\outputs`.
- Device test pending; ready for signing/install and split-data placement. NUP had no icon (blank app icon); iPad M5 rendering/performance unverified. Pipeline generated no archive, so first launch may compile Metal 4 bases on-device.


## Ocarina of Time rebuild: 2026-11-07

- Integrated upstream `seedds/nxnative/main` through `24fe1e5a8a6fb21eebe6b0c0ff6078b387d7da57` into customized main. Integration commit: `d0b99c98013257cdd3a85e7ce388f70d72c8685a`; Windows build source commit (chain header): Windows build source revision: `03776c36afad16bba5867b315816a4e38e826301` (chain `436d1b968069`).
- Relevant upstream work includes OoT profile/pipeline prewarm seeds, HMMA accumulator and LDSM fixes, texture storage/residency and cached-view page-fault fixes, mesh/depth corrections, and encoder alias barriers. No AV1 decoder change landed in this upstream range; existing dav1d fallback remains.
- Reused extracted v1.2.0 RomFS, rewritten modules, split shader set, and verified shader translation/Metal CAS caches. The nine Windows checkout files whose text matched canonical source were normalized to canonical LF bytes; source and toolchain fingerprints then matched. No full shader regeneration was necessary. Reused 42,848 shader translations; iOS Metal stage restored 42,848/42,848 libraries from cache, 0 failures.
- Toolchain: .NET 10.0.403, SDK 26.5, LLVM 23.1.4, Metal 32023.850 using authorized `--allow-other-metal`; workspace lock retained at `F:\Temp\0400486024DEC000\build\tools\windows-toolchain.lock`.
- IPA: `F:\Temp\0400486024DEC000\outputs\ZeldaOcarinaOfTime-canonical.ipa` (44,151,271 bytes), SHA-256 `069d6699a65a55b5773f08cc52c4820a5f908a221ca4ead7b65812fe6e59a969`; ZIP CRC and bundle identity checks passed (`org.nxnativewindows.0400486024dec000`).
- Split data: `F:\Temp\0400486024DEC000\outputs\ZeldaOcarinaOfTime-canonical-data` (33,731,096,012 payload bytes). RomFS is unchanged: 26,247,576,430 bytes, SHA-256 `872de47b913bb97890880e9f17dccedc4144953a258e9a6aecf04c379427a669`. Replace only `msl\b-ff71f68d44fa.img` with `msl\b-436d1b968069.img` (7,483,519,582 bytes, SHA-256 `c7feae18551fb893b988b26ec0fb8a3ce1eafcd8d6679cce1f306467ced37d67`); retain `romfs.img`.
- iPad M5 test remains pending. Check intro/movie artifacts and sustained frame pacing, then gameplay and streamed terrain for 15-45 minutes. No pipeline archive was generated; first launch may prewarm/build Metal 4 pipelines on device.

## Upstream sync ‚Äî 2026-11-17

- Fetched `upstream/main` at `422ec2409500da4637294b8b0ab0811755f2142b0` and merged it into customized `main` from `39690ce25c0e936c1458770eff0753867e7b57fe`. The range contains 446 upstream-only and 148 fork-only commits. Windows infrastructure remains in the merge; upstream core NVN and shader tooling were retained where conflicts overlapped. Existing customized save-folder sync and split-data launcher paths were retained.
- Port changes worth revisiting: OoT memory residency fix `6f50de00` removes a pool-walk allocation path associated with ~6.7 GB of excess allocation; uniform-copy contention fix `12a44e09`; OoT task/mesh pipeline prewarm `dbf84998` and iPad list `47773ed1`; movie picture-rate/cadence work `af286190`, `063fd073`, `9f824c7d`; storage texture transition fix `6c3aeb37` and streamed texture fixes `6d9edb07`, `6c676444`; Hyrule Field pipeline hitch reduction `5e1c1aec`.
- Mario Kart World: dynamic-resolution heap recycling `707cac95` cut measured residency commits 970‚Üí272 and texture memory 1.8‚Üí0.34 GB; p50/p95 frame time was 16.7/24 ms on M6, with GPU time unchanged, so this supports memory/frame-pacing improvement rather than a direct FPS claim. Queue drain `34ada028` and corrected GPU timing `3304d6a0`, `c4aa24c5` improve pacing/resolution decisions. MKW v1.8.0 frame-step fingerprint `6815810d` addresses slow motion and is not an FPS fix.
- Other relevant changes include MSL 3.2 barrier preservation `6dad3406`, HMMA repeated-B optimization `013c8755`, 3‚Äì6x cold pipeline archive opening `d9f05398`, iOS ProMotion reporting `c8744e4f`, and bundling prewarm pipelines in IPAs `422ec240`.
- Windows validation on clean `D:\NXNativeBuilds\main-upstream-merge-validation`: builder, staging, and split-data suites pass (30 passed, 1 skipped); Python compilation passes. Fixed Windows-only `fcntl` and `SIGHUP` import failures in `shader_cache.py` and `build_ipa_from_nsp.py` (commits `c842b33b`, `ef613042`). Remaining blocker: upstream removed the committed managed translator DLL set when switching to native-only packaging; `win/doctor.py` reports the DLL missing, and the Windows wrapper still expects it. The old extraction-mode test also targets packager functions removed upstream and needs updating. No full Windows IPA build was attempted. Do not rebuild game ports as part of this sync; existing artifacts and records remain above, with device validation still required.


## Celeste upstream integration and build+ßuÁ‚ùÁT 2026-11-17

- Upstream tip `fb18e83acd443aa2e7d94652538c021129696632` merged as `4ad360e58b81c3b69cc5eb859dd01c8c069c8dff`; Windows compatibility follow-up `7c83c1703c1295a1fcc39ee2f127e66ceed9a800` is pushed to customized `origin/main`. The primary Windows checkout stayed untouched.
- Follow-up restores Windows operation with upstream native-only `nx_extract` packaging by building and source-verifying a temporary .NET Windows apphost; replaces POSIX process-group cleanup on Windows; aligns game/profile and translator APIs; normalizes shader virtual paths before grouping and regenerates the documented chain header to `1e3e632f2540`. Removed the obsolete `dm_mem_guard` call removed upstream.
- Validation: `win/doctor.py` passes; Windows suite 31 passed, 1 optional skip; focused committed shader-chain regression passed; modified Python files compile and `git diff --check` passes. SDK 26.5 compile check passed earlier, and the Celeste build compiled/linked 271 ARM64 objects after the final linker fix.
- The Windows XIP extractor successfully extracted the official Xcode 27.2 iPhoneOS SDK. Production code now compiles against the iOS 27.1 UIViewReservedRegion APIs; physical Duo behavior remains unverified.
- The earlier Celeste iOS 26.5 build reused the registered v1.4.1.1 (v589824) extraction and 26 Metal libraries for chain 1e3e632f2540; it is superseded by the SDK 27.2 build below.
- 2026-11-18 Celeste build: source origin/main 3817179d90e857950496551c7910f6f83952307b plus the existing four local orientation/metadata edits. SDK 27.2/24B8118, deployment target 26.0, LLVM 23.1.4, .NET 10.0.403, Metal 32023.850. Reused the 1,218-file extraction, rewrite, shader split, and all 26/26 translated Metal libraries; compiled and linked 271/271 ARM64 objects.
- Current IPA: F:\NXNative\Celeste\output\Celeste.ipa, 31,079,329 bytes, SHA-256 830d0c7a27fed0942da350cea31d9b10344892d5506de9c27c0c1506a036dc4c. Info.plist records iphoneos27.2/24B8118; ARM64 Mach-O LC_BUILD_VERSION records SDK 27.2, minOS 26.0. Bundle ID is unchanged, the increased-memory entitlement is embedded in an ad-hoc executable signature, and no provisioning profile is embedded.
- Split-data ZIP: 865,760,554 bytes, SHA-256 e1389e8ea667967b73f604bc2c6036b78d0bb5a68f37a156c4f55f598b887eac; full CRC passed. It contains romfs.img and msl/b-1e3e632f2540.img and is byte-identical to the existing Synology ZIP, so that compatible data package was reused.
- Delivered and SHA-256 verified at the existing /volume1/Media/iOS/Celeste/Celeste.ipa; prior IPA preserved as /volume1/Media/iOS/Celeste/Celeste.rollback-before-27.2-20261118.ipa. Physical iPhone Duo validation: owner confirms edge-to-edge layout, controller input, and touch controls work as intended. Fit/Fill choice, save behavior, and sustained performance remain unreported.



## Metroid Dread update - 2026-11-18

- Updated title 010093801237C000, base plus v2.1.0 update (v327680), using customized main 951e6ba0851d9c4e3aa852acf7b905f57e08e8ca and SDK 27.2/build 24B8118.
- Reused the 9,779-file extraction, module rewrites, shader split, and all 1,010 translated/compiled Metal shader libraries for chain 1e3e632f2540. The new IPA compiled and linked 271/271 ARM64 app objects.
- IPA: F:\Temp\010093801237C000\Metroid Dread v2.1.0-sdk27.2.ipa, 20,836,030 bytes, SHA-256 `f4d5bb69a19aadad9315b3cb4cd39a6d5b0995d2c03800d3e6d519434ab80f1b`. Mach-O and Info.plist record iOS SDK 27.2; all four orientations are enabled.
- Reused split-data ZIP (5,119,641,517 bytes, SHA-256 `c54c7cae7bac0b84aacf7070e055de8b01554847bfdc052678ced3332748f87c`); CRC passed and it contains RomFS plus shader image.
- Delivered to `/volume1/Media/iOS/Metroid Dread`; previous IPA is preserved as `Metroid Dread v2.1.0.rollback-before-27.2-20261118.ipa`. Owner confirms the SDK 27.2 build works on the iPhone Duo and looks correct.


## iPhone Duo game updates - 2026-11-18

- Mario + Rabbids Kingdom Battle v1.9.0 (v589824), title 010067300059A000: built from customized main 5c3d2b39 with SDK 27.2/build 24B8118. Reused 4,009 extracted base/update files, four DLCs, rewrites; generated 11,625 current-chain shader libraries. Compiled/linked 271 ARM64 app objects. IPA 29,879,140 bytes, SHA-256 `af7042a46045c15bb5fc6c10d7253502bbb43dd9f012da7b5dd9e8ce5b32f5d0`; data ZIP 5,410,310,297 bytes, SHA-256 `723bcf41e9d7217cb541e5c3fbc2070cf5e4d3fbbdf2f7f96f573c944885b7bc`.
- Super Mario Odyssey v1.4.1 (v393216), title 0100000000010000: built from customized main 82cc93ef with SDK 27.2/build 24B8118. Reused 4,977 extracted files and rewrites; compiled 27,984 current-chain shader libraries and 271 ARM64 app objects. IPA 19,406,850 bytes, SHA-256 `d6c2fef13006de714fe301939e8f696d0b5c7d031fe1cc768c58d85d51410100`; data ZIP 6,919,851,025 bytes, SHA-256 `2982753c1e98d6fa9330e22268a5e0ccb750a1374fdc7a90f16c62d933ee8ead`.
- The Legend of Zelda: Echoes of Wisdom v1.1.0 (v196608), title 01008CF01BAAC000: built from customized main 4ae839f0 with SDK 27.2/build 24B8118. Reused 10,971 extracted files and rewrites; verified the 36 regenerated BNSH map rows preserve the same shader hashes/source offsets; compiled 9,858 current-chain shader libraries and 271 ARM64 app objects. IPA 36,412,303 bytes, SHA-256 `1476c0652e2da8b6b97ff2c61cc69be8ef9898fee3ff942c2b0a2e4e8fbf0fac`; data ZIP 6,492,575,869 bytes, SHA-256 `b9986d13b7d49371b030f9eb6d5d000b54b9aefa9fd4de3a02dd50329548d96b`.
- Delivered to the existing `/volume1/Media/iOS` folders. Previous Rabbids and Echoes IPA/data pairs remain under `rollback-before-27.2-20261118` names. The prior Odyssey rollback files were present after checksum verification but are absent from the final folder; no copy was found in the checked Synology recycle/library paths. Recovery from D: workspaces remains unverified. Physical Duo gameplay tests for these three builds are pending.


## Celeste Increased Memory Limit IPA refresh (prior SDK 26.5 build, superseded)

- Repacked only the Celeste app from existing extraction, rewrite, shader split, and 26/26 Metal caches using customized source `81e7c580e86df2aea56890b9750a37e542549d5e`, `--entitlements`, and the established `org.nxnativewindows.01002b30028f6000` bundle ID. The Windows builder already defaults to requesting this entitlement; the 2026-11-17 deliverable had explicitly used `--no-entitlements`.
- Confirmed the IPA's ARM64 executable contains a code-signature XML entitlement blob with `com.apple.developer.kernel.increased-memory-limit = true`; ZIP CRC and bundle identity pass. New IPA: `/volume1/Media/iOS/Celeste/Celeste.ipa`, 31,077,631 bytes, SHA-256 `18cac8495d0e79d4197c5141315de5383b8dc8d0b79c36ea787d0725204c96e0`.
- Data ZIP is unchanged. The no-entitlement IPA was preserved as `Celeste.pre-entitlement-20261118.ipa`; the original 2026-10-31 rollback remains. SideStore reinstall and on-device status/runtime validation are still needed to confirm what the installed signature retains.


## Celeste SideStore entitlement follow-up ∫w^~)ﬁt 2026-11-18

- Bundle ID in the entitlement-enabled IPA is still `org.nxnativewindows.01002b30028f6000`. Its executable requests `com.apple.developer.kernel.increased-memory-limit=true`; no NXNative identifier change is indicated.
- SideStore issue [#1616](https://github.com/SideStore/SideStore/issues/1616) describes the same failure on free Apple teams: SideStore does not enable the modern `INCREASED_MEMORY_LIMIT` App ID capability through Developer Services v1, so the generated provisioning profile and installed signature omit it. The proposed SideSign fix [#4](https://github.com/SideStore/SideSign/pull/4) is still open as of this note.
- This is downstream of the IPA request. Confirm the installed app's provisioning profile and executable signature contain the entitlement; setting the capability in the developer account alone may not mean SideStore included it in its installed profile. A reported workaround was enabling the App ID capability through Xcode, reimporting the IPA that carries the request, then reinstalling through SideStore. If the account is paid or the entitlement is present in the installed signature, investigate a different path.


## Metroid Dread update+ßuÁ‚ùÁT 2026-11-18

- Built title `010093801237C000`, v2.1.0/v327680, from customized source `64cfdac9e8130db1428798c7e0e93b7270013867` (upstream `fb18e83acd443aa2e7d94652538c021129696632`, merge `4ad360e58b81c3b69cc5eb859dd01c8c069c8dff`). Existing ROMs in `F:\\NXNative\\Metroid Dread` were left untouched.
- No previous per-title build cache existed; old split data used chain `764aff238713`, incompatible with current `1e3e632f2540`. Fresh extraction/rewrite and 1,010 shader translations/Metal libraries were built in `F:\\Temp\\010093801237C000`; all 1,010 compiled successfully. New outputs/caches remain there for reuse.
- Windows toolchain: SDK 26.5, LLVM 23.1.4, .NET 10.0.403, Metal 32023.850 with `--allow-other-metal`; `DMSH_PROCS=0`. IPA built with `--entitlements` and preserved bundle ID `org.nxnativewindows.010093801237c000`.
- IPA: 20,833,749 bytes, SHA-256 `c3b066cb00957e392d63aeb04ef484140409289702eaaa3c6e4b197f375d30f4`; ARM64, title/bundle identity, XML entitlement request, ZIP integrity, and Apple `codesign --verify --strict` passed.
- Split data ZIP: 5,119,641,517 bytes, SHA-256 `c54c7cae7bac0b84aacf7070e055de8b01554847bfdc052678ced3332748f87c`; full ZIP CRC and RomFS image parse passed (11,338 entries), current-chain MSL image included. Delivered with matching hashes to `/volume1/Media/iOS/Metroid Dread`; October 31 IPA/data are preserved as rollback.
- Relevant shared upstream changes include command-memory grants (`bf93977b`), buffer-copy/texture-upload ordering (`23427a7b`), submission-tail and idle-block retirement (`3fe574df`), viewport recording origin (`8f51289d`), and shader SHFL lane masking (`fb18e83a`). These may improve rendering correctness, memory/submit behavior, and shader correctness; no Dread-specific FPS gain or physical-device result is claimed. Gameplay testing remains pending.

## Super Smash Bros. Ultimate SDK 27.2 update - 2026-11-18/19

- Profile refresh 87b3501f updates 36 regenerated shader variant labels. All 35,012 shader records match by package, stage, hash, and source offset when #var labels are ignored.
- Built title 01006A800016E000, update 13.0.5/v2031616, from customized main 87b3501f with all 99 supplied DLC packages. The original XCI/NSP/DLC files remain untouched.
- SDK 27.2/build 24B8118, min iOS 26.0; ARM64 IPA, bundle org.nxnativewindows.01006a800016e000; 271/271 app objects compiled. Build log confirms the increased-memory entitlement was requested.
- Compiled 35,012/35,012 current-chain shader libraries for 1e3e632f2540 with Metal 32023.850 and --allow-other-metal; no shader failures. No pipeline archive was generated; first launch may build Metal 4 bases.
- Split data contains RomFS, the current shader image, and all 99 AOC images. The Windows builder's first output omitted nested DLC inputs; restored the CRC-verified same-version AOC images from the preserved build, updated the manifest, and regenerated the ZIP. Final manifest records 101 payload files and 21,293,333,599 bytes.
- IPA: F:\Temp\01006A800016E000\outputs\SuperSmashBrosUltimate-v13.0.5-sdk27.2.ipa, 117,552,600 bytes, SHA-256 10ce77ffb6ad68ded4873f483b4287fc11ee10cfdcbfdc874f8a75cf18c1fea2. Data ZIP: F:\Temp\01006A800016E000\outputs\SuperSmashBrosUltimate-v13.0.5-data.zip, 20,341,619,988 bytes, SHA-256 3b38b531b2f7e833305c0bd310fdade9cf7bfc906108b6006aa226d92e21cc55.
- Delivered as SuperSmashBrosUltimate.ipa and SuperSmashBrosUltimate-data.zip in /volume1/Media/iOS/Smash Bros Ultimate; transfer hashes match. The previous IPA/data ZIP remain as rollback-before-27.2-20261118. Physical iPhone Duo gameplay testing remains pending.


## Octopath Traveler II and Triangle Strategy builds - 2026-11-19

- Strict profile validation passed after refreshing maps from retained split tables. Octopath II v1.1.1/v131072 has 13,980 shader identities. Triangle Strategy v1.1.1/v262144 has 25,887. Its two Unreal archives decode to 26,504 entries before deduplication (1,540 Global + 24,964 Newera), yielding the upstream-documented 25,887 unique shaders. The former 23,622 count was remap rows: all shader keys/stages match, with 2,265 exact tuples and other source occurrence/index changes. No payload loss was found.
- Upstream 16e3e24f explains Octopath's normalized source labels/full extraction; 8d62601f changes UE duplicate-key canonical selection. Octopath selectors were corrected for normalized Engine/Majesty labels with original group totals preserved. Shader facts/pairs are unchanged in both profiles; Triangle map changes are identifiers/order only.
- Built from customized source 17291cf with SDK 27.2/build 24B8118, Metal 32023.850 (--allow-other-metal), chain 1e3e632f2540, increased-memory entitlement requested. No translation failures/lost shaders. Packed library counts are one below records (Octopath 13,979/13,980; Triangle 25,886/25,887). Triangle reports c1_full not proven bounded for 2,285 shaders; Octopath reports 25. No pipeline archive was generated; first launch may compile Metal 4 base pipelines.
- Octopath IPA: /volume1/Media/iOS/Octopath Traveler II/Octopath Traveler II v1.1.1.ipa, 46,908,468 bytes, SHA-256 5de7afa3b86dd69219a476438931931be52fa3305816e0d6c8b56aa327647e33. Data ZIP: 6,601,552,699 bytes, SHA-256 368142b8fde91df3d7369c6d4fe20a25af3e3eebef2d54a99119e8611fa5495e. Synology hashes matched; the local ZIP was removed after verification to reclaim SSD space.
- Triangle IPA: /volume1/Media/iOS/Triangle Strategy/Triangle Strategy v1.1.1.ipa, 47,228,564 bytes, SHA-256 ce1fb9cba7ae9e7e3a43f3b3b32b9dbbb86972e79d64d74bca79322c24255398. Data ZIP: 7,918,756,491 bytes, SHA-256 b4cd1c149ea87a264f2d5164a868c694bd0c9b129695a033963b9c547c26e182. ZIP CRC and transfer hashes passed. No rollback packages existed at initial delivery; the crash-reproduction IPAs have since been preserved as pre-allocator-fix rollback files. Physical-device gameplay validation remains pending.


## Octopath Traveler II / Triangle Strategy startup crash fix - 2026-11-19

- Device logs confirm the increased-memory entitlement and about 7.97 GB of headroom. Both crashed with SIGSEGV at 0x18 during main DT_INIT immediately after nninitStartup, before gameplay. The common failure was Unreal allocator initialization, not memory entitlement or shader translation.
- Octopath's rewriter cuts the FMallocBinned3 constructor and emits OBS_UE_MALLOC at that site. The runtime hook incorrectly required a literal NOP, rejected the observation-gate branch, and returned before registering the allocator callback. Triangle had the same generated cut/gate but lacked its runtime build-ID/vtable record.
- Commit 076f3fb6 accepts a verified unconditional observation-gate branch at the cut site and registers Triangle Strategy v1.1.1's UE4.27 allocator layout (main build 9cb4490e..., vtable 0x625c508, cut 0xd197d8). The host allocator source object was recompiled in both app-only rebuilds.
- Rebuilt both apps from the existing extraction, rewrite, and shader artifacts; SDK 27.2/build 24B8118. No shader translation or split-data regeneration was needed. IPA CRC, title/bundle identity, ARM64 executable, Mach-O SDK version 27.2, entitlement request, and embedded allocator gate were verified. Physical-device retest is required before calling the crash resolved.
- Updated Octopath IPA: /volume1/Media/iOS/Octopath Traveler II/Octopath Traveler II v1.1.1.ipa, 46,907,861 bytes, SHA-256 e14a0775e6aa4804cdc55ca066e4600aa430f0ada4cb0056352c1ae892675cce. Triangle IPA: /volume1/Media/iOS/Triangle Strategy/Triangle Strategy v1.1.1.ipa, 47,228,600 bytes, SHA-256 1d57a9483af5ac4222e785e562def23102328f60f6f6d0d7f562e41d5122707d. Both are delivered in their existing folders; data ZIPs are unchanged.
- Previous crashing IPAs are retained beside the new builds with the suffix pre-allocator-fix-20261119.


## Synology iOS library path - 2026-11-19

- The current destination is /volume1/Media/iOS/<Game>/. /volume1/Media/Roms/iOS/ is the retired path; do not use it for new game builds.
- Octopath Traveler II and Triangle Strategy v1.1.1 IPAs and data ZIPs are in their existing /volume1/Media/iOS/ game folders. Temporary duplicates under the retired path were removed.

## OoT upstream sync and rebuild - 2026-11-20

- Customized main includes upstream 8a06d255 in merge da88a960. The documented generator produced shader chain edb6fea84983. Windows doctor passed; Windows tests passed 11 with 1 optional skip; split-sharc tests passed 4/4. The restored Windows rewriter and iOS split-data/save-sync hooks are present.
- Reviewed open OoT/Duo PRs. #2891 widens game camera output only above 16:9; it does not change edge-to-edge app sizing and does not fit Duo inner-panel shape, so it was not applied. #3042 remains draft; #2840 targets 40 fps on 120 Hz and is unrelated to Duo layout.
- OoT v1.2.0 update v131072, title 0400486024DEC000. Strict profile passed at 42,847 shaders. Reused the 24.4 GB extraction; rewrote modules, reran shader split, and translated all 42,847 libraries for chain edb6fea84983.
- Build used SDK 27.2/build 24B8118 and Metal 32023.850 with the explicit allow-other-metal override (lock expects 32023.922). No pipeline archive; device may compile Metal 4 base pipelines on first run.
- IPA: 44,853,835 bytes, SHA-256 640fb2da9a1b8451b6ed56b0a265874ac2492b793e228e65e0bbd2473c12a55e. ARM64, SDK 27.2 Mach-O/Info.plist, memory entitlement present, unsigned/no provisioning.
- Split-data ZIP: 30,590,530,831 bytes, SHA-256 2a7d358785c5b8bb5008f95e335b96ae3ebcd60e714ba1246a8473cc0b0faa86. ZIP CRC passed; contains RomFS, nxw_data.tsv, README, and msl/b-edb6fea84983.img. Delivered to /volume1/Media/iOS/Zelda Ocarina of Time; prior IPA and ZIP retained as Rollback-20261120. Physical Duo gameplay remains untested.


## Disco Elysium survey and extraction - 2026-11-22

- The base NSP and update are title 01006C5015E84000. Base display 1.0.0 main build 8cd5adbf3bbf1d5d526e21a9b42bfe23; update display 1.0.13 v851968 main build 7c463c12553bab2d98dd6d579d60af07. SDK 11.4.9, Unity 2020.3.12f1, 64-bit ARM, NVN, modules main/subsdk0/sdk, 11 GLSLC outputs, and one NRO/NRR pair.
- Survey and game extraction are under F:\Temp\01006C5015E84000. The original NSPs remain untouched; workspace inputs are same-volume hard links. Update RomFS extraction completed: 2,127 files, 6,786.9 MB image. Profile inference created only a workspace provisional game.tsv (5 GB reserve, 4.375 GB alias region, 3.2 GB app pool); no profile was registered in dm/games and no shader tables were fabricated.
- The Windows build stopped before shader splitting/translation: installed Metal toolchain 32023.850 (metalfe-custom-windows) mismatches dmsh_chain.lock's tested 32023.922.4. Do not use --allow-other-metal or proceed to full shader translation until a matching validated compiler is available. No IPA/GameData package exists. Temporary key copy was ACL-restricted and removed after extraction; original remains at /volume1/Media/iOS/1_Development Files/prod.keys.
- Upstream integration remains 182cb5fb with status docs 48cc96e7, pushed to customized origin/main. Focused Windows regressions, doctor, and Windows tests passed. Next: resolve the Metal toolchain fingerprint, then run strict shader split/translation validation and continue the Windows IPA + split GameData build.
