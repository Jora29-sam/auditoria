import streamlit as st

# Diccionario con la info de cada auditoría
auditorias = {
    "Auditoría Interna": {
        "descripcion": "",
        "icono": "🏢",
        "imagen": "https://img.icons8.com/ios/452/organization.png"
    },
    "Auditoría Externa": {
        "descripcion": "Es realizada por un ente independiente. Verifica el cumplimiento de normas legales, regulaciones y estándares internacionales.",
        "icono": "🔍",
        "imagen": "https://img.icons8.com/ios/452/audit.png"
    },
    "Auditoría de Sistemas": {
        "descripcion": "Evalúa la seguridad, confiabilidad y eficiencia de la infraestructura tecnológica. Incluye redes, software, hardware y procesos TI.",
        "icono": "💻",
        "imagen": "https://img.icons8.com/ios/452/computer.png"
    }
}

# Título de la app
st.title("📊 Tipos de Auditoría en TIC")

# Botones en la barra lateral
st.sidebar.header("Selecciona un tipo de auditoría")
tipo = st.sidebar.radio("Tipos disponibles:", list(auditorias.keys()))

# Mostrar la información seleccionada
st.subheader(f"{auditorias[tipo]['icono']} {tipo}")
st.write(auditorias[tipo]['descripcion'])
st.image(auditorias[tipo]['imagen'], width=200)

# Extra opcional: video o recurso multimedia
if tipo == "Auditoría de Sistemas":
    st.video("https://www.youtube.com/watch?v=Yw3j8o4z2aY")  # ejemplo
