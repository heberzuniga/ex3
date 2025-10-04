# ex3 — Validador de contraseñas (i18n) — Streamlit + unittest

Reglas:
- Longitud mínima 10
- Incluye mayúscula, minúscula, dígito y símbolo
- No contiene el nombre de usuario (normalizado, sin acentos, insensible a may/min)
- No tiene 3+ caracteres consecutivos iguales
- Sin espacios al inicio/fin

## Estructura
```
ex3/
├─ app.py
├─ domain.py
├─ test_domain.py
├─ requirements.txt
└─ .gitignore
```

## Ejecutar localmente
```bash
python -m venv .venv
. .venv/Scripts/activate  # Windows
# source .venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
streamlit run app.py
```

## Despliegue en Streamlit Community Cloud
- Repo GitHub con esta carpeta `ex3/`.
- **Main file path**: `ex3/app.py`.
