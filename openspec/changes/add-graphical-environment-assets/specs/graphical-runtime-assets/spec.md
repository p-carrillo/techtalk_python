## ADDED Requirements

### Requirement: Asset Root Resolution
The system SHALL resolve the graphical asset root by checking candidate directories in order and selecting the first existing path.

#### Scenario: Preferred alias path exists
- **WHEN** both `.ia/assets` and `.ai/assets` exist
- **THEN** the system MUST select `.ia/assets` as the active asset root

#### Scenario: Fallback path exists
- **WHEN** `.ia/assets` does not exist and `.ai/assets` exists
- **THEN** the system MUST select `.ai/assets` as the active asset root

#### Scenario: No asset path available
- **WHEN** no configured candidate asset root exists
- **THEN** the system MUST start with placeholder rendering mode and emit a startup warning

### Requirement: Semantic Asset Catalog
The system SHALL expose a semantic catalog that maps gameplay/UI keys to concrete asset files under the resolved asset root.

#### Scenario: Entity sprite lookup
- **WHEN** gameplay requests `player.default` or `enemy.basic.red`
- **THEN** the catalog MUST return a deterministic file path and metadata for that key

#### Scenario: Missing key lookup
- **WHEN** gameplay requests a non-registered asset key
- **THEN** the catalog MUST return a placeholder descriptor and register a recoverable warning

### Requirement: Cached Image Loading
The system SHALL cache loaded image surfaces by catalog key to avoid redundant disk I/O during runtime.

#### Scenario: First load for key
- **WHEN** a sprite key is requested for the first time
- **THEN** the system MUST load the image from disk and store it in cache

#### Scenario: Repeated load for key
- **WHEN** the same sprite key is requested again
- **THEN** the system MUST serve the cached surface without re-reading the file
