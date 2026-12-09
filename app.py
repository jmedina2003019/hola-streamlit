import pandas as pd
import streamlit as st

# 1. Configuración y título
st.set_page_config(page_title="Hola mundo de Jenaro Medina", page_icon="👋")
st.title("Hola mundo de Jenaro Medina")

# 2. Saludo personalizado
st.header("Saludo")
nombre = st.text_input("¿Cómo te llamas?")
if nombre:
    st.success(f"¡Hola, {nombre}! Gracias por visitar mi app.")

# 3. Gráfica de barras controlada por un deslizador
st.header("Gráfica de barras")
factor = st.slider("Multiplica las ventas por:", min_value=1, max_value=10, value=1)
ventas = pd.DataFrame(
    {"Ventas": [12, 19, 7, 15, 10]},
    index=["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"],
)
st.bar_chart(ventas * factor, sort=False)  # sort=False respeta el orden de los días

# 4. Mapa con mi lugar favorito
st.header("Mi lugar favorito")
st.write("Paseo de Montejo, Mérida, Yucatán")
lugar = pd.DataFrame({"lat": [20.9934], "lon": [-89.6185]})
st.map(lugar, zoom=14)

# 5. Botón de globos
st.header("¡A celebrar!")
if st.button("Lanzar globos 🎈"):
    st.balloons()
