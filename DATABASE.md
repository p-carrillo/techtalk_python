# DATABASE.md

## Motor de Persistencia
El proyecto utilizara `SQLite` como sistema de persistencia local.

## Patron de Acceso a Datos
El acceso a datos se realizara mediante repositorios:
- Los repositorios abstraen lectura y escritura.
- El resto de capas no deben ejecutar SQL directo.
- Cada repositorio encapsula consultas, mapeo y validaciones de persistencia.

## Principios de Implementacion
1. Separar claramente modelo de dominio y modelo de persistencia.
2. Centralizar la inicializacion de la base de datos y migraciones.
3. Usar transacciones para operaciones de escritura relevantes.
4. Mantener consultas simples y orientadas a casos de uso del juego.

## Casos de Uso Esperados
- Guardado de puntuaciones.
- Configuracion basica del jugador.
- Estado minimo de progreso (si aplica).
