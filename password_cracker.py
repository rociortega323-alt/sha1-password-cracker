# password_cracker.py
import hashlib
import os

def crack_sha1_hash(hash, use_salts=False):
    """
    Intenta encontrar la contraseña cuyo SHA-1 es 'hash' dentro del
    archivo 'top-10000-passwords.txt'. Si use_salts=True probará también
    combinaciones con los salts listados en 'known-salts.txt' (salt+pwd y pwd+salt).

    Devuelve la contraseña si la encuentra, o la cadena:
        "PASSWORD NOT IN DATABASE"
    """
    pwd_file = "top-10000-passwords.txt"
    salt_file = "known-salts.txt"

    # Verificar existencia de archivos (ayuda a debug si algo falta)
    if not os.path.isfile(pwd_file):
        raise FileNotFoundError(f"Falta el archivo: {pwd_file}")
    if use_salts and not os.path.isfile(salt_file):
        raise FileNotFoundError(f"Falta el archivo: {salt_file}")

    # Cargar contraseñas
    with open(pwd_file, "r", encoding="utf-8", errors="ignore") as f:
        passwords = [line.rstrip("\n\r") for line in f]

    # Si no se usan salts, comparar directamente
    if not use_salts:
        for pwd in passwords:
            if hashlib.sha1(pwd.encode("utf-8")).hexdigest() == hash:
                return pwd
        return "PASSWORD NOT IN DATABASE"

    # Si se usan salts, cargarlos y probar salt+pwd y pwd+salt
    with open(salt_file, "r", encoding="utf-8", errors="ignore") as f:
        salts = [line.rstrip("\n\r") for line in f]

    for pwd in passwords:
        # probar sin salt por si acaso (aunque tests con salts suelen requerir salt)
        if hashlib.sha1(pwd.encode("utf-8")).hexdigest() == hash:
            return pwd

        for salt in salts:
            # salt + password
            candidate1 = (salt + pwd).encode("utf-8")
            if hashlib.sha1(candidate1).hexdigest() == hash:
                return pwd

            # password + salt
            candidate2 = (pwd + salt).encode("utf-8")
            if hashlib.sha1(candidate2).hexdigest() == hash:
                return pwd

    return "PASSWORD NOT IN DATABASE"
