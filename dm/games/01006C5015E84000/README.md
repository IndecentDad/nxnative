# Disco Elysium — native touch profile

Profile: Switch title 01006C5015E84000, update v851968 / 1.0.13.
Verified v1.0.13 module IDs from the local survey:
- main: 7c463c12553bab2d98dd6d579d60af07
- subsdk0 (NintendoSDK_movie): cc5159d2f4b4d255a387f1411abb5807
- sdk: 5bb30f7980902b19b8babdc891061ef2

The profile enables `op_mode handheld` and `pad_layout touch` (Tap). Tap sends touches to the game's native touchscreen input and draws no virtual gamepad controls; the existing top-center menu gear remains available to switch layouts. Physical controllers remain supported. Handheld mode follows the existing Normal performance mode. `fps_target 30` preserves the game's reported original target; no Boost, 60 FPS, resolution, or guest-code patch is enabled.

The touch behavior, module order, Unity 2020.3 shader grouping, 16 MB system resource, and memory-region values follow upstream's Disco Elysium v1.0.12 bring-up report [#1959](https://github.com/seedds/nxnative/issues/1959). The v1.0.13 survey independently confirms the 5 GB reserve, 4.375 GB alias region, 256 MB stack, 16 MB system resource, the same `subsdk0` / `sdk` IDs, and the new main ID recorded above. Both the current Windows provisional-profile generator and issue #1959 select `app_pool 0x80000000`; this remains an unmeasured runtime guess until device memory/address-region testing.

The prior v1.0.13 package notes contain no device log or gameplay validation, despite a report that it previously stopped before the menu. The crash cause is unresolved. The current build uses the 2 GB pool selected by the current generator, but no device retest is available here. Test cold and warm launches on Duo and M5 iPad, character creation, first gameplay, taps, dialogue, menus, saves/loads and controller handoff. No local v1.0.12 ROM was found.

## Upstream review — December 8, 2026

Customized baseline: `64a55f60c`; latest upstream main reviewed on December 8: `2ee675e7e`.

The customized baseline already implements Tap through `pad_layout touch`, passes unclaimed touches to the game in handheld mode, leaves the gear/menu visible, retains the simple and full virtual layouts, and supports physical controllers. This is the path used by issue #1959; no shared runtime patch was needed.

Reviewed upstream `12c5b2626` (in-game touch-control customization) and `a724b12da` (2D/3D touch layout geometry). They add useful customization to the virtual controls but do not enable Tap/native touch; Tap hides those controls. They were not included because they do not improve this profile's requested behavior and would expand the change to shared UI code.

Reviewed upstream `7427dca25`, `3aa445087`, and `c718f7ea7` for startup prewarm caps, memory guards and critical-pressure eviction. The generated v1.0.13 `pso_manifest.tsv` contains only its explanatory header: there is no compatible seed list or device `pso_user.tsv` available. No speculative 6,000–8,000-row manifest was created, and these shared prewarm changes were not cherry-picked because no Disco-specific warm list exists and their default behavior affects other profiles. The package relies on runtime pipeline compilation and the supported runtime prewarm path if device/user manifests are later supplied.

The upstream open-PR review found no pending Disco Elysium, Unity touch, or matching Windows build fix to apply. No experimental PR was used. The installed Windows Metal compiler is 32023.850; this build used the explicit process-scoped `--allow-other-metal` override. Upstream's strict tested compiler lock remains unchanged. Device rendering/gameplay validation is still required before merging the feature branch.

The survey found one ordinary `.nro` and one `.nrr`; the Windows builder collected and rewrote the registered NRO successfully. Reviewed upstream `b4e003303` / `cc72698b0` for shared decompression and dictionary-compressed `.nro.zs` collection; this title has no `.nro.zs`, so no additional NRO code is needed. The main module BSS is 3.4 MB; the upstream large-module BSS backing and large-stack changes do not match this profile's measured module layout. No memory patch was added; device address-region use still requires a Mac/device bring-up.


After `12e5cb082`, reviewed upstream commits `aaf55f166` (prewarm inbox seed importer), `c9c4ba8cc` (OPUS game port), `ce0df28a5` (GUI library discovery), and `2ee675e7e` (Skyrim default); none changes Disco or the relevant touch, NRO, Unity, or memory paths. The current upstream tree has no Disco profile or community `pso_manifest.tsv.gz`. Upstream also has a launcher command to download community prewarm manifests and the seed importer, but neither can supply data for this title yet; they were not added to this experimental branch. No relevant pending PR was found.
