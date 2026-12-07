# Ocarina of Time mobile optimization

The feature branch starts from published customized main `c268e717845bd201ca28fd32af9e85d016dfa3d1`, built on upstream `806fabe19829080aab4606fd3bbd33628c7b0ff9`. The playable Duo comparison build comes from the separate December 6 integration. Its shader chain is `546f466e4807`. This branch uses `c1a21333f502` and requires its own GameData.

The target is title `0400486024DEC000`, update `v131072` (profile version 1.1.1). Executable build IDs are `e0f3ccfaf50065ae4ea01eb5aeb13b1a` (main), `b0110087a7b339ef74588d3bd0b4dd5d` (subsdk0), and `1643a838814f9c10c696f930ed681e7f` (sdk). The bundle keeps `org.nxnativewindows.0400486024dec000` for app identity and save continuity.

## Source comparison

HookLink X4 tag `v5.0` is `722e12493ad805b8413f4f96947708f8eddf0d8e`. Its engine receipt pins `dsi-hub/nxnative` at `ca34072f5cb30aebcc43530b7d0d4734a5d8ee86`. The engine includes upstream `c0fdbda57db3d670c5fca0f216d86be2a752f4bd` through merge `cb67df12`. The referenced kid-with-sword-remake L branch was reviewed at `ecc592a4c46704ac9fe9ea169ab6620cff9ccdc4` and upstream at `c9b656d46cbd4b709b0fd835e46f067afbec692f`. [X4 release](https://github.com/dsi-hub/HookLink/releases/tag/v5.0), [engine receipt](https://github.com/dsi-hub/HookLink/blob/v5.0/Resources/engine.json), [kid-with-sword-remake](https://github.com/cheemu21/kid-with-sword-remake/tree/ecc592a4c46704ac9fe9ea169ab6620cff9ccdc4), [upstream](https://github.com/seedds/nxnative/commit/c9b656d46cbd4b709b0fd835e46f067afbec692f)

| Area | Finding and decision |
| --- | --- |
| MetalFX | Published main already handles color classification, format and region checks, direct input where supported, and same-dispatch fallback. HookLink `c9aaed502`, adapted from kid FF4/L4/L5/V19, skips three native dispatches and uses six terminal variants. A refused terminal can leave the current frame without the skipped outputs. This build recognizes the six verified terminals and retains the upstream game passes. Full-chain substitution and its GPU savings remain open. |
| Shadows | HookLink `cf81dc19b` and `516c1233` scale large depth allocations and update viewports, scissors, and sampling. Their copy handling can skip texture operations. The exact allocation and copy contract need device evidence before offering Half or Quarter. |
| Textures | HookLink `c370a6c95` and kid L7/L7.1 omit the highest mip of some compressed textures. Removed-level readback, explicit LOD, texture views, sparse textures, and UI exclusions need further validation. Full mip quality stays in use. |
| CPU and pacing | HookLink `6255076f` supplied the opt-in 40% acquire and 55% frame-worker CPU time budgets. Its draw-skip deadline was left out. Kid `44ee3fe7` lowered worker QoS and `e1a4b745` reverted it when work lagged and draw counts rose. Upstream `5fc927d5e` supplied the separate 40 FPS frame-step backport. |
| Pipeline preparation | The original seed has 25,163 rows. The runtime key decoder accepted all descriptors and all referenced keys were in the 42,847-entry shader map. The two Duo recordings yielded 529 unique compatible route rows, packaged as an OoT-only seed. The opt-in mode warms up to 6,000 render, compute and mesh entries, starting with device history, then the recorded route, then the original seed. It preserves the archive after an early stop and makes demand-built entries eligible on the next start. Adapted from upstream `c3ff3e79a`, `3aa445087`, `28d41fc9d`, and `c718f7ea`. |
| Later candidates | Upstream `7e6c9c2b` exports offline descriptors and caches metal-tt batches. Its exporter still needs a matching host. Upstream `7c00eae1` changes per-view Vert+ handling and menu shading. Kid `8a25e664` updates per-pool lookup generations. Read-ahead, upload batching, occlusion, allocator and lifetime changes, and frame generation need separate evaluation. |

The existing MIT notice credits seedds for the engine. HookLink's MIT license credits the 2026 HookLink contributors. Individual changes are attributed in the commit messages and above.

## Device test

- **Frame rate** offers 40 FPS on iOS for the verified OoT build with `FRAME_STEP_120`. The 25 ms hold uses three ticks on a 120 Hz screen. Thermal limits, Low Power Mode, unsupported display refresh, and a pinned 60 Hz display link can reduce the cap to 30. The existing 30 and 60 choices retain their step units.
- **Mobile thread budget** (`DM_MOBILE_RT_BUDGET=1`) and **Bounded startup prewarm** (`DM_OOT_PSO_BOUNDED=1`) are disabled by default. Both require the verified OoT build and iOS. The bounded option leaves additional pipelines to demand, keeps the memory safeguard, and skips exhaustive pair preparation. An explicit `DM_PSO_MANIFEST=off` still turns prewarm off.
- **Game's upscaler** defaults to Game's own. MetalFX also recognizes the six verified VR terminal shaders on this build. Each eligible dispatch uses the existing texture, color, HDR, and geometry checks.

1. Start with 40 FPS, Game's own upscaler, Frame generation off, and the current picture shape. Use bounded startup before the first experimental launch. Begin with Metal Classic on the Duo and confirm that the M5 iPad Pro renders correctly with the same settings before comparing Metal 4 separately. Fix brightness, console mode, render scale, display selection, and power mode across each pair.
2. Use the prior IPA with its own GameData for the reference and the experimental IPA with its own GameData for the candidate. Keep the same save slot and route. Give each build a warm-up pass and check for launcher values locked by `Documents/env.txt`.
3. Measure the same title-to-save load and five-minute route through Kokiri Forest and Hyrule Field. Record load time, warm CPU/GPU frame times, dropped or late frames, time at 40 FPS and time to each thermal state. Alternate A/B and B/A after cooling. Compare runs that start at the same thermal state and record the active FPS cap.
4. Change one option per pair. Compare the mobile thread budget on and off with bounded prewarm enabled. Then compare Game's own and MetalFX at the same thread setting. Record brightness, HUD, movies, aspect ratio, and specific MetalFX refusals. Test 16:9 separately if picture framing needs investigation.

The previous Duo runs reached 39.6, 36.4, and 38.6 FPS in cool windows and 32.7–35.0 FPS warm. Device measurements are required to assess whether the candidate improves on those numbers.

## Build and rollback

- Synology worktree `/volume1/docker/nxnative-oot-mobile-optimization`. Windows worktree `F:/NXNative/1_Development/Worktrees/oot-mobile-optimization`, linked to `F:/NXNativeWindows`. The branch is `feature/oot-mobile-optimization`.
- NUP `F:/NXNative/LoZ Ocarina of Time/LoZ Ocarina of Time.nup`. The existing `F:/Temp/0400486024DEC000/extract/v131072/RomFS.img` is linked into `F:/Temp/0400486024DEC000/mobile-optimization` and verified by the NUP packer.
- SDK is `F:/NXNative/1_Development/SDKs/Xcode_27.2/iPhoneOS.sdk` (27.2 build 24B8118). LLVM/LLD is 23.1.4. Metal is 32023.850 with process-scoped `--allow-other-metal`. The production lock remains at 32023.922.4. The Windows builder compiles the managed translator from the verified checkout and uses 12 parallel shader threads in this build. Use `--gpu none` for on-device compilation and matching split data.
- Source rollback is `rollback/pre-oot-mobile-optimization-c268e717`. Revert an individual feature commit in a new branch to remove its change. For device rollback, reinstall the shipped IPA and its matching `546f466e4807` GameData under the same bundle ID. Preserve the save folder.

### Build checkpoint

The completed Windows build ran from `f85f9f2a34f834020fcfefee7d512d013c5b5580`. It verified embedded translator source `7080e9e3e039fa06` and reused the verified RomFS and all three rewritten modules. The 42,847 shader libraries were compiled for chain `c1a21333f502`; this first pass had zero shader-library cache hits. The build used Metal 32023.850 with process-scoped `--allow-other-metal`; the strict production lock remains at 32023.922.4. It used `--gpu none`, emitted no offline pipeline archive, and relies on supported runtime pipeline creation and prewarming. The generated shader log noted 650 `c1_full.tsv` shaders were not proven bounded, with no lost shaders or compilation failures. The NUP contains no game icon.

- IPA: `/volume1/Media/iOS/Zelda Ocarina of Time/Mobile Optimization/f85f9f2a34f8/ZeldaOcarinaOfTime-MobileOpt-f85f9f2a34f8.ipa`, 44,888,559 bytes, SHA-256 `26af04416249836c7148a21e143390607d05dcb4057e9a8536c80633ab616f28`.
- Matching GameData: `/volume1/Media/iOS/Zelda Ocarina of Time/Mobile Optimization/f85f9f2a34f8/ZeldaOcarinaOfTime-MobileOpt-f85f9f2a34f8-Data.zip`, 30,833,263,476 bytes, SHA-256 `aafe1c9cf63478a9a352429913f0403aa3d4bdd74d2afa78afdf7b2f8895cc33`.
- The pushed feature tip is `6be9d4effe678e5d46cfd63be60078a91d11e590`; commits after the pinned build revision only change documentation. `origin/main` remains `c268e717845bd201ca28fd32af9e85d016dfa3d1`. These artifacts are experimental and await Duo and M5 iPad Pro rendering and performance tests.

Host validation covered 107 focused Python tests, 124 frame-step checks, and 30 Windows builder tests. Windows LLVM cross-compiled the affected runtime files against SDK 27.2 for OoT and control profiles. Launcher settings matched published main for Donkey Kong Bananza, Mario Kart World, Echoes of Wisdom, Super Mario Bros. Wonder and the Super Mario 3D All-Stars multi-program control. Physical rendering, thermal behavior, and any FPS gain await the device run.
