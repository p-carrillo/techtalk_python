# TESTING.md

## Libreria de Testing
Se utilizara `pytest` como libreria principal de pruebas.

## Norma Obligatoria
Cada nueva funcionalidad debe incluir pruebas antes de considerarse terminada.

## Estrategia de Pruebas
1. Pruebas unitarias para logica de entidades y sistemas.
2. Pruebas de integracion para escenas, repositorios y persistencia SQLite.
3. Uso de dobles de prueba cuando una dependencia externa no sea relevante para el caso.

## Cobertura Esperada
- Colisiones y movimiento.
- Reglas de puntuacion.
- Transiciones de escenas.
- Lectura y escritura en repositorios.

## Criterio de Aceptacion
No se fusionan cambios con pruebas fallando ni funcionalidades sin pruebas asociadas.
