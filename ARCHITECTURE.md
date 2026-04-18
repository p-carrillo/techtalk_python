# ARCHITECTURE.md

## Objetivo
Definir una arquitectura mantenible para un Space Invaders en Python, separando escenas, entidades y sistemas.

## Jerarquia de Directorios Propuesta
```text
project/
  src/
    core/
      game.py
      game_loop.py
      config.py
    scenes/
      base_scene.py
      menu_scene.py
      gameplay_scene.py
      game_over_scene.py
    entities/
      player.py
      enemy.py
      projectile.py
    systems/
      input_system.py
      movement_system.py
      collision_system.py
      render_system.py
      score_system.py
    repositories/
      score_repository.py
    persistence/
      sqlite_connection.py
      migrations/
    assets/
      sprites/
      sounds/
  tests/
    unit/
    integration/
```

## Reglas de Arquitectura
1. `scenes` orquesta estados del juego (menu, gameplay, game over).
2. `entities` representa objetos del dominio del juego.
3. `systems` procesa logica sobre entidades (movimiento, colision, render).
4. `core` contiene bootstrap y ciclo principal.
5. Persistencia y repositorios quedan desacoplados del loop principal.

## Game Loop Definido
Flujo base por frame:
1. Captura de input.
2. Actualizacion de logica (`update`) por sistemas.
3. Resolucion de colisiones y eventos.
4. Renderizado (`render`).
5. Control de tiempo para mantener FPS objetivo.

El loop debe ser determinista por tick en logica y desacoplado del render cuando sea necesario.
