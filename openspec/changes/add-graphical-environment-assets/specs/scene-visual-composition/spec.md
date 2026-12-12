## ADDED Requirements

### Requirement: Layered Gameplay Rendering
The rendering pipeline SHALL compose each gameplay frame in deterministic layer order.

#### Scenario: Standard gameplay frame
- **WHEN** a gameplay frame is rendered
- **THEN** drawing MUST occur in order: background, entities, effects, HUD

#### Scenario: Multiple entities in frame
- **WHEN** player, enemies and projectiles are visible
- **THEN** all visible entities MUST be rendered using their assigned sprite keys in the entities layer

### Requirement: HUD Visualization
The gameplay scene SHALL render a HUD using available UI assets for score and lives indicators.

#### Scenario: Render player lives
- **WHEN** player has remaining lives
- **THEN** HUD MUST display the configured life icon repeated for each remaining life

#### Scenario: Render score digits
- **WHEN** score value is updated
- **THEN** HUD MUST render score digits that match the current value in the same frame or next frame tick

### Requirement: Placeholder Fallback Rendering
The scene renderer SHALL preserve playability when a sprite cannot be loaded by substituting a visible placeholder.

#### Scenario: Missing enemy sprite
- **WHEN** an enemy sprite file is missing or unreadable
- **THEN** the renderer MUST draw a placeholder primitive for that enemy and continue the frame without crash

#### Scenario: Missing HUD sprite
- **WHEN** a HUD icon file is missing or unreadable
- **THEN** the renderer MUST draw text or primitive fallback for the HUD element and continue updating gameplay
