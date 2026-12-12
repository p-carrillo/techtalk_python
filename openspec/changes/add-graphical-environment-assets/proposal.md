## Why

El juego actualmente funciona con lógica y pruebas, pero carece de una capa visual completa que aproveche los recursos gráficos disponibles. Implementar ahora el entorno gráfico permite validar jugabilidad real, mejorar la experiencia y habilitar iteraciones de diseño visual con una base estable.

## What Changes

- Integrar un pipeline de carga y uso de sprites para jugador, enemigos, proyectiles y UI desde el paquete de assets del proyecto.
- Introducir configuración centralizada de rutas de assets para soportar el directorio real `.ai/assets` y alias compatible para la referencia solicitada `.ia/assets`.
- Renderizar fondo y HUD básico (vidas/puntuación) con assets existentes, manteniendo compatibilidad con el loop actual.
- Definir fallback visual controlado cuando un recurso no exista para evitar bloqueos de ejecución.
- Añadir pruebas unitarias/integración para validación de resolución de rutas y renderizado mínimo de escena.

## Capabilities

### New Capabilities
- `graphical-runtime-assets`: Carga, resolución y validación de assets gráficos del juego para entidades y UI.
- `scene-visual-composition`: Composición visual de gameplay y HUD con sprites, capas y fallbacks.

### Modified Capabilities
- None.

## Impact

- Código afectado: `src/core/config.py`, `src/systems/render_system.py`, `src/scenes/gameplay_scene.py`, potencialmente entidades para metadatos visuales.
- Pruebas: nuevas pruebas en `tests/unit/` y `tests/integration/` para rutas de assets y rendering básico.
- Dependencias/sistema: sin cambios de base de datos; posible incorporación de utilidades de carga de imagen según framework gráfico actual.
- Riesgo principal: discrepancia de ruta `.ia/assets` vs `.ai/assets`, mitigada con resolución/alias explícito en configuración.
