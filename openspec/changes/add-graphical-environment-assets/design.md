## Context

El proyecto ya tiene una base de Space Invaders con escenas, entidades, sistemas y pruebas, pero la experiencia visual es mínima y no consume de forma consistente los sprites existentes. El paquete de recursos gráficos disponible está en `.ai/assets` (con la necesidad de soportar la referencia funcional `.ia/assets` para el flujo de trabajo), y debe integrarse sin romper la arquitectura actual por capas (`core`, `scenes`, `systems`) ni las reglas de pruebas existentes.

## Goals / Non-Goals

**Goals:**
- Definir una estrategia única de resolución de rutas de assets con fallback entre `.ia/assets` y `.ai/assets`.
- Introducir un catálogo de sprites para jugador, enemigos, proyectiles, efectos y UI desacoplado de la lógica de juego.
- Permitir composición visual de gameplay (fondo, entidades, HUD) con render determinista por frame.
- Mantener testabilidad con pruebas de resolución de recursos y renderizado mínimo.

**Non-Goals:**
- Rediseñar el game loop o migrar a una arquitectura ECS diferente.
- Incorporar audio, animaciones complejas por estados o editor de assets.
- Cambiar persistencia SQLite o contratos de repositorios.

## Decisions

1. Resolver assets desde configuración central en `core/config.py`.
   - Decisión: añadir `asset_root_candidates = [".ia/assets", ".ai/assets"]` y resolver en tiempo de arranque al primer directorio existente.
   - Rationale: elimina rutas hardcodeadas dispersas y reduce riesgo por diferencias de naming entre entornos.
   - Alternativa considerada: ruta única configurable por variable de entorno. Rechazada por mayor fricción local y menos robustez por defecto.

2. Introducir un `AssetCatalog` (módulo liviano) con claves semánticas.
   - Decisión: mapear claves (`player.default`, `enemy.basic.red`, `laser.player`, `hud.life`) a rutas de archivo, cargadas de forma perezosa.
   - Rationale: desacopla lógica de nombres de archivo y facilita reemplazos/fallback.
   - Alternativa considerada: referenciar archivos directamente desde escenas/sistemas. Rechazada por acoplamiento alto y repetición.

3. Mantener `render_system` como punto único de dibujo.
   - Decisión: ampliar `render_system` para recibir superficies precargadas y capas de draw order (background -> entities -> effects -> HUD).
   - Rationale: preserva arquitectura vigente y facilita pruebas de integración de frame.
   - Alternativa considerada: render por escena completo sin sistema compartido. Rechazada por duplicación en escenas.

4. Fallback seguro ante assets faltantes.
   - Decisión: cuando una textura no exista o falle carga, usar un sprite placeholder (rectángulo de color/tamaño estándar) y registrar advertencia.
   - Rationale: evita fallo total en runtime y acelera iteración.
   - Alternativa considerada: fallar en arranque al primer asset ausente. Rechazada para no bloquear desarrollo incremental.

## Risks / Trade-offs

- [Rutas inconsistentes `.ia/assets` vs `.ai/assets`] -> Mitigación: resolver candidatos en orden y cubrir con tests unitarios de path resolution.
- [Costo de carga de imágenes en runtime] -> Mitigación: cache de superficies en `AssetCatalog` con carga lazy y reutilización por clave.
- [Acoplamiento accidental entre entidades y librería gráfica] -> Mitigación: entidades exponen solo metadatos visuales, no objetos de rendering.
- [Regresiones visuales en resoluciones distintas] -> Mitigación: definir resolución base y escalado explícito en render system con tests de integración simples.
