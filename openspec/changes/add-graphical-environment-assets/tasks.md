## 1. Asset Resolution Foundation

- [x] 1.1 Add asset root candidate configuration in `src/core/config.py` with ordered fallback `.ia/assets` -> `.ai/assets`.
- [x] 1.2 Implement a resolver utility that selects the first existing asset root and exposes placeholder mode when none exists.
- [x] 1.3 Add unit tests for resolver behavior across preferred, fallback, and missing-root scenarios.

## 2. Asset Catalog and Loading

- [x] 2.1 Create an `AssetCatalog` module with semantic keys for player, enemies, projectiles, effects, and HUD.
- [x] 2.2 Implement lazy image loading with in-memory cache by catalog key to prevent repeated disk reads.
- [x] 2.3 Add unit tests for catalog lookup, missing key fallback, and cache-hit behavior.

## 3. Gameplay Visual Composition

- [x] 3.1 Extend `src/systems/render_system.py` to render deterministic layers: background, entities, effects, HUD.
- [x] 3.2 Update gameplay scene wiring so render system consumes catalog keys and resolved surfaces for visible entities.
- [x] 3.3 Implement placeholder primitive rendering for missing entity/HUD sprites without stopping the game loop.

## 4. HUD Integration

- [x] 4.1 Add HUD life icon rendering using UI assets mapped by catalog key.
- [x] 4.2 Add score digit rendering using UI numeral assets, synchronized with score updates.
- [x] 4.3 Add integration tests covering HUD updates and continued frame rendering when HUD assets are missing.

## 5. Verification and Documentation Alignment

- [x] 5.1 Run full test suite (`pytest`) and fix regressions introduced by graphical integration.
- [x] 5.2 Update README/runtime docs to describe asset directory expectations and `.ia`/`.ai` compatibility behavior.
- [x] 5.3 Perform manual gameplay smoke test to confirm visual layering, sprite fallback, and HUD correctness.
