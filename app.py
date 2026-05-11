import streamlit as st
from services.openai_service import generar_guion
from utils.pdf_reader import extraer_texto_pdf

st.set_page_config(
    page_title="Guionista Técnico IA",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Guionista Técnico IA")
st.caption("Transforma texto literario o PDF en guion técnico audiovisual")

api_key = st.text_input(
    "OpenAI API Key",
    type="password"
)

archivo_pdf = st.file_uploader(
    "📄 Subir archivo PDF",
    type=["pdf"]
)

texto_manual = st.text_area(
    "✍️ O pega texto manualmente",
    height=250
)

texto_final = ""

if archivo_pdf is not None:
    texto_final = extraer_texto_pdf(archivo_pdf)

    st.success("PDF cargado correctamente")

    with st.expander("📖 Texto extraído del PDF"):
        st.write(texto_final)

elif texto_manual.strip():
    texto_final = texto_manual

formato = st.selectbox(
    "Formato audiovisual",
    [
        "Cine",
        "Serie",
        "Cortometraje",
        "TV",
        "Storyboard Técnico"
    ]
)

modo_fidelidad = st.checkbox(
    "Modo Fidelidad Absoluta",
    value=True
)

if st.button("✨ Transformar en Guion Técnico"):

    if not api_key:
        st.error("Introduce tu API Key")

    elif not texto_final.strip():
        st.error("Debes introducir texto o subir PDF")

    else:

        with st.spinner("Transformando contenido..."):

            resultado = generar_guion(
                api_key,
                texto_final,
                formato,
                modo_fidelidad
            )

            st.success("Guion generado correctamente")

            st.subheader("🎬 Resultado")

            st.text_area(
                "Guion Técnico",
                resultado,
                height=600
            )

            st.download_button(
                label="📥 Descargar TXT",
                data=resultado,
                file_name="guion_tecnico.txt",
                mime="text/plain"
            )
