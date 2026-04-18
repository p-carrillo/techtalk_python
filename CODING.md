# CODING.md

## Convenciones de Python
Seguiremos las convenciones estandar de Python:
- `PEP 8` para estilo de codigo.
- `PEP 257` para docstrings.
- Nombres descriptivos para modulos, clases, funciones y variables.
- Tipado con `type hints` en interfaces publicas.

## Principios de Diseno
Aplicaremos principios `SOLID` en la implementacion:
1. Single Responsibility: cada clase o modulo con una responsabilidad clara.
2. Open/Closed: extender comportamiento sin romper codigo existente.
3. Liskov Substitution: subclases sustituibles sin efectos inesperados.
4. Interface Segregation: interfaces pequenas y especificas por contexto.
5. Dependency Inversion: depender de abstracciones, no de detalles concretos.

## Practicas Minimas de Codigo
- Evitar logica duplicada.
- Mantener funciones pequenas y enfocadas.
- Preferir composicion sobre herencia cuando sea posible.
- Documentar decisiones no triviales en comentarios breves.
