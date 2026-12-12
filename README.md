# Space Invaders (Python)

Implementacion de Space Invaders en Python siguiendo estos artefactos:
- `AGENTS.md`
- `DATABASE.md`
- `CODING.md`
- `ARCHITECTURE.md`
- `TESTING.md`

## Requisitos
- Python 3.11+
- Dependencias de `requirements.txt`

## Instalacion
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Ejecutar juego
```bash
python3 -m src.main
```

## Assets Graficos
- El runtime busca assets en este orden: `.ia/assets` y luego `.ai/assets`.
- Si `.ia/assets` no existe, el juego usa `.ai/assets` automaticamente.
- Si no se encuentra ninguno de los dos directorios, el juego entra en modo fallback
  y renderiza placeholders para mantener jugabilidad sin bloquear ejecucion.

## Ejecutar tests
```bash
pytest -q
```

## Estructura
- `src/core`: configuracion, game loop y runtime.
- `src/scenes`: menu, gameplay, game over.
- `src/entities`: player, enemy, projectile.
- `src/systems`: input, movimiento, colision, score, render.
- `src/repositories` y `src/persistence`: SQLite + repositorios.
- `tests/unit` y `tests/integration`.
