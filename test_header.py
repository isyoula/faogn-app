"""
Test de l'en-tête HTML
"""
import streamlit as st
import config

st.set_page_config(layout="wide")

# Test de l'en-tête HTML
header_html = f"""
<style>
    .fao-header {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 10px 0;
        margin-bottom: 10px;
        background-color: #f0f0f0;
        border: 2px solid #0077B6;
        border-radius: 5px;
    }}
    .fao-header-left {{
        display: flex;
        align-items: center;
        gap: 20px;
        flex: 1;
        padding-left: 20px;
    }}
    .fao-logo {{
        width: 80px;
        height: 80px;
        object-fit: contain;
        flex-shrink: 0;
    }}
    .fao-title-section {{
        display: flex;
        flex-direction: column;
        gap: 5px;
    }}
    .fao-title {{
        font-size: 1.8rem;
        font-weight: bold;
        color: #0077B6;
        margin: 0;
        line-height: 1.1;
    }}
    .fao-zone {{
        font-size: 0.95rem;
        color: #333;
        margin: 0;
        line-height: 1.2;
    }}
    .fao-date-section {{
        text-align: right;
        display: flex;
        flex-direction: column;
        gap: 2px;
        padding-right: 20px;
    }}
    .fao-date-label {{
        font-size: 0.85rem;
        color: #666;
        margin: 0;
        line-height: 1;
    }}
    .fao-date-value {{
        font-size: 1.2rem;
        font-weight: bold;
        color: #0077B6;
        margin: 0;
        line-height: 1.2;
    }}
</style>

<div class="fao-header">
    <div class="fao-header-left">
        <img src="{config.FAO_LOGO_URL}" class="fao-logo" alt="Logo FAO">
        <div class="fao-title-section">
            <h1 class="fao-title">PORTAIL DE SUIVI DES PROJETS FAO</h1>
            <p class="fao-zone"><b>Zone d'Intervention :</b> Guinée</p>
        </div>
    </div>
    <div class="fao-date-section">
        <p class="fao-date-label">📅 <b>Date du Rapport</b></p>
        <p class="fao-date-value">07 décembre 2025</p>
    </div>
</div>
"""

st.markdown(header_html, unsafe_allow_html=True)

st.markdown("---")

st.title("Test de l'En-tête")
st.write("Si vous voyez l'en-tête ci-dessus avec le logo et le titre sur la même ligne, ça fonctionne !")
st.write("Sinon, il y a un problème avec le HTML/CSS.")
