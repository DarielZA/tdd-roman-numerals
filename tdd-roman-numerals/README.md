# Ejercicio 2 – TDD: Conversión de Números Romanos a Arábigos

Este proyecto implementa una función `convert_number(roman)` que convierte números romanos a arábigos,
siguiendo la metodología **Test-Driven Development (TDD)**.

## Objetivo

- Recibir un número romano como cadena, por ejemplo:
  - `"III"`, `"IX"`, `"XX"`, `"MCMXCIV"`
- Devolver su valor en número arábigo también como **cadena**, por ejemplo:
  - `convert_number("III")  -> "3"`
  - `convert_number("XX")   -> "20"`

## Metodología TDD (Red → Green → Refactor)

1. **RED**  
   - Escribir una prueba unitaria para el caso más simple (`"I" -> "1"`).
   - Ejecutar la prueba y comprobar que falla (la función aún no existe o no está implementada).

2. **GREEN**  
   - Escribir el mínimo código necesario en `convert_number` para que la prueba pase.
   - Ejecutar las pruebas y comprobar que pasan.

3. **REFACTOR**  
   - Mejorar el código (limpieza, legibilidad, estructura) sin cambiar su comportamiento.
   - Verificar que las pruebas siguen pasando.

4. **Repetir el ciclo**  
   - Añadir nuevos casos de prueba cada vez más complejos:
     - Múltiples "I" (`"II"`, `"III"`).
     - Nuevos símbolos (`"V"`, `"X"`).
     - Notación sustractiva (`"IV"`, `"IX"`, `"XL"`, `"XC"`).
     - Combinaciones (`"XIV"`, `"LVIII"`, `"MCMXCIV"`).
   - Siempre bajo la secuencia RED → GREEN → REFACTOR.

## Estructura del proyecto

```text
tdd-roman-numerals/
├─ README.md
├─ src/
│  └─ convert_number.py
└─ tests/
   └─ test_convert_number.py
