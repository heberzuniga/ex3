import unicodedata
import string

SYMBOLS = set(string.punctuation)

def _normalize(s: str) -> str:
    # quita acentos y pasa a minúsculas
    nfkd = unicodedata.normalize("NFKD", s)
    return ''.join(ch for ch in nfkd if not unicodedata.combining(ch)).lower()

def is_strong_password(pwd: str, username: str) -> bool:
    """Valida contraseña fuerte:
    - Longitud mínima 10
    - Incluye mayúscula, minúscula, dígito y símbolo
    - No contiene el nombre de usuario (normalizado, sin acentos, case-insensitive)
    - No tiene 3+ caracteres consecutivos iguales
    - No tiene espacios al inicio/fin
    """
    if not isinstance(pwd, str) or not isinstance(username, str):
        return False
    if pwd.strip() != pwd:
        return False
    if len(pwd) < 10:
        return False

    has_upper = any(c.isupper() for c in pwd)
    has_lower = any(c.islower() for c in pwd)
    has_digit = any(c.isdigit() for c in pwd)
    has_symbol = any(c in SYMBOLS for c in pwd)

    if not (has_upper and has_lower and has_digit and has_symbol):
        return False

    # no 3+ repetidos consecutivos
    streak = 1
    for i in range(1, len(pwd)):
        streak = streak + 1 if pwd[i] == pwd[i-1] else 1
        if streak >= 3:
            return False

    uname = _normalize(username)
    if uname and uname in _normalize(pwd):
        return False

    return True
