import streamlit as st
import google.generativeai as genai
from PIL import Image
import pandas as pd
import json

st.set_page_config(page_title="Extractor Local", layout="wide")
st.title("🤖 Extractor de Facturas (Versión Estable)")

api_key = st.sidebar.text_input("Pega tu API Key de Gemini", type="password")

if api_key:
    try:
        genai.configure(api_key=api_key)
        
        # Intentamos con el nombre más compatible para regiones de Latinoamérica
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        archivo = st.file_uploader("Sube la factura o cierre", type=["jpg", "jpeg", "png"])

        if archivo is not None:
            imagen = Image.open(archivo)
            st.image(imagen, caption="Documento", width=400)

            if st.button("Extraer Datos ✨"):
                with st.spinner("Leyendo..."):
                    prompt = "Analiza la imagen y extrae: Fecha, Proveedor, RTN y Total en formato JSON puro."
                    
                    # Forzamos la respuesta
                    response = model.generate_content([prompt, imagen])
                    
                    # Limpiamos la respuesta de la IA
                    clean_text = response.text.replace('```json', '').replace('```', '').strip()
                    datos = json.loads(clean_text)
                    
                    st.success("¡Logrado!")
                    st.table(pd.DataFrame([datos]))

    except Exception as e:
        st.error(f"Error: {e}")
        st.info("Si el error persiste, intenta crear una NUEVA API Key en Google AI Studio.")
else:
    st.info("Introduce tu API Key en la izquierda.")