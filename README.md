# Space Invaders (Python)

Implementacion completa de Space Invaders en `pygame` sin assets externos.

## Requisitos

- Python 3.10+
- `pygame`

## Instalacion

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Ejecutar

```bash
python space_invaders.py
```

## Controles

- `A / D` o flechas izquierda/derecha: mover nave
- `ESPACIO`: disparar
- `ENTER` o `ESPACIO`: empezar/reiniciar
- `ESC`: salir

## Caracteristicas

- Oleadas de enemigos con dificultad progresiva por nivel.
- Disparos enemigos con ritmo dinamico.
- Bunkers destructibles.
- Puntuacion, nivel, vidas y record persistente (`.space_invaders_highscore`).
- Pantallas de inicio y game over.
