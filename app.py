import streamlit as st
from io import StringIO
import unittest
from domain import is_strong_password

st.set_page_config(page_title="Validador de contraseñas", page_icon="🔒", layout="centered")
st.title("🔒 Validador de contraseñas (i18n rules)")

st.markdown(
    """
**Reglas**  
- Longitud mínima **10**  
- Incluye mayúscula, minúscula, dígito y símbolo  
- No contiene el nombre de usuario (normalizado, sin acentos)  
- No tiene 3+ caracteres consecutivos iguales  
- Sin espacios al inicio/fin
    """
)

with st.form("pwd_form"):
    username = st.text_input("Username", value="José")
    pwd = st.text_input("Password", type="password", value="Abcdef1!xy")
    submitted = st.form_submit_button("Validar")

if submitted:
    ok = is_strong_password(pwd, username)
    if ok:
        st.success("Contraseña fuerte ✅")
    else:
        st.error("Contraseña inválida ❌ (revisa reglas)")

st.divider()
st.subheader("🧪 Pruebas unitarias (unittest)")

if st.button("Run tests"):
    stream = StringIO()
    suite = unittest.defaultTestLoader.discover(".", pattern="test_*.py")
    runner = unittest.TextTestRunner(stream=stream, verbosity=2)
    result = runner.run(suite)
    st.text(stream.getvalue())
    st.write(f"""
**Resumen**  
- Passed: {result.wasSuccessful()}  
- Ran: {result.testsRun}  
- Failures: {len(result.failures)}  
- Errors: {len(result.errors)}
""")
