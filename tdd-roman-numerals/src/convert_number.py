# convert_number.py

def convert_number(roman: str) -> str:
    """
    Convierte un número romano (cadena) a un número arábigo (cadena).
    Ejemplos:
        convert_number("III") -> "3"
        convert_number("IX")  -> "9"
        convert_number("XX")  -> "20"
    Se asume que la entrada es un número romano válido en mayúsculas.
    """

    roman_values = {
        "I": 1,
        "V": 5,
        "X": 10,
        "L": 50,
        "C": 100,
        "D": 500,
        "M": 1000
    }

    total = 0
    i = 0
    n = len(roman)

    while i < n:
        # Si hay un símbolo siguiente y el actual es menor que el siguiente,
        # entonces es una notación sustractiva (ej. IV, IX, XL, etc.)
        if i + 1 < n and roman_values[roman[i]] < roman_values[roman[i + 1]]:
            total += roman_values[roman[i + 1]] - roman_values[roman[i]]
            i += 2  # saltamos dos caracteres
        else:
            total += roman_values[roman[i]]
            i += 1

    # La función debe devolver una cadena según el enunciado
    return str(total)
