# Disco Elysium — native touch profile

Profile: Switch title 01006C5015E84000, update v851968 / 1.0.13.
Verified v1.0.13 module IDs from the local survey:
- main: 7c463c12553bab2d98dd6d579d60af07
- subsdk0 (NintendoSDK_movie): cc5159d2f4b4d255a387f1411abb5807
- sdk: 5bb30f7980902b19b8babdc891061ef2

The profile enables `op_mode handheld` and `pad_layout touch` (Tap). Tap sends touches to the game's native touchscreen input and draws no virtual gamepad controls; the existing top-center menu gear remains available to switch layouts. Physical controllers remain supported. Handheld mode follows the existing Normal performance mode. `fps_target 30` preserves the game's reported original target; no Boost, 60 FPS, resolution, or guest-code patch is enabled.

The touch behavior, module order, Unity 2020.3 shader grouping, 16 MB system resource, and memory-region values are based on upstream's Disco Elysium v1.0.12 bring-up report [#1959](https://github.com/seedds/nxnative/issues/1959). The report's `app_pool 0x80000000` was explicitly provisional; the v1.0.13 survey independently confirms the 5 GB reserve, 4.375 GB alias region, 256 MB stack, 16 MB system resource, and the same `subsdk0` / `sdk` IDs, while main changes to the ID recorded above. The local survey inferred a different pool size (`0xCD500000`), so the chosen 2 GB pool is a compatibility hypothesis from the v1.0.12 report, not a measured v1.0.13 validation. Device startup and memory behavior must be checked before promoting this profile.

The prior v1.0.13 package notes contain no device log or gameplay validation, despite a report that it previously stopped before the menu. The crash cause is therefore unresolved. The local build must be tested cold and warm on Duo and M5 iPad before merge; test character creation, first gameplay, taps, dialogue, menus, saves/loads and controller handoff. No local v1.0.12 ROM was found.

Shader prewarming uses only compatible lists included with the selected update/build. Do not reuse user shader caches or manifests across versions unless the pipeline key and module/build fingerprints match. No device-specific prewarm data is included in the profile.
