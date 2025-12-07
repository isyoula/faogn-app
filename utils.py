"""
Utilitaires et fonctions communes
"""
import pandas as pd
import streamlit as st
from pathlib import Path
from typing import Optional
import config
from datetime import datetime
import io
import base64

def load_projects_data() -> pd.DataFrame:
    """
    Charge les données des projets depuis le fichier CSV ou crée des données initiales
    
    Returns:
        pd.DataFrame: DataFrame des projets
    """
    try:
        if Path(config.PROJECTS_DB_PATH).exists():
            df = pd.read_csv(config.PROJECTS_DB_PATH)
            # Validation des colonnes requises
            missing_cols = set(config.REQUIRED_PROJECT_COLUMNS) - set(df.columns)
            if missing_cols:
                st.warning(f"Colonnes manquantes dans les données: {missing_cols}. Utilisation des données par défaut.")
                return pd.DataFrame(config.INITIAL_PROJECTS_DATA)
            return df
        else:
            # Créer les données initiales
            df = pd.DataFrame(config.INITIAL_PROJECTS_DATA)
            df.to_csv(config.PROJECTS_DB_PATH, index=False, encoding='utf-8-sig')
            return df
    except Exception as e:
        st.error(f"Erreur lors du chargement des données: {e}")
        return pd.DataFrame(config.INITIAL_PROJECTS_DATA)

def save_projects_data(df: pd.DataFrame) -> bool:
    """
    Sauvegarde les données des projets dans le fichier CSV
    
    Args:
        df: DataFrame des projets à sauvegarder
        
    Returns:
        bool: True si la sauvegarde a réussi
    """
    try:
        df.to_csv(config.PROJECTS_DB_PATH, index=False, encoding='utf-8-sig')
        return True
    except Exception as e:
        st.error(f"Erreur lors de la sauvegarde des données: {e}")
        return False

def validate_projects_dataframe(df: pd.DataFrame) -> tuple[bool, str]:
    """
    Valide que le DataFrame contient toutes les colonnes requises
    
    Args:
        df: DataFrame à valider
        
    Returns:
        tuple[bool, str]: (valide, message_erreur)
    """
    if df.empty:
        return False, "Le fichier est vide."
    
    missing_cols = set(config.REQUIRED_PROJECT_COLUMNS) - set(df.columns)
    if missing_cols:
        return False, f"Colonnes manquantes : {', '.join(missing_cols)}"
    
    # Vérifier les types de données (sans modifier le DataFrame original)
    try:
        # Tester la conversion sans modifier
        pd.to_numeric(df['budget'], errors='raise')
        pd.to_numeric(df['beneficiaries'], errors='raise')
        pd.to_numeric(df['latitude'], errors='raise')
        pd.to_numeric(df['longitude'], errors='raise')
        pd.to_datetime(df['start_date'], errors='raise')
    except Exception as e:
        return False, f"Erreur de format de données : {e}"
    
    return True, "Validation réussie"

def format_currency(amount: float) -> str:
    """
    Formate un montant en devise
    
    Args:
        amount: Montant à formater
        
    Returns:
        str: Montant formaté
    """
    return f"${amount:,.0f}"

def format_number(number: float) -> str:
    """
    Formate un nombre avec séparateurs
    
    Args:
        number: Nombre à formater
        
    Returns:
        str: Nombre formaté
    """
    return f"{number:,.0f}"

def get_current_date_formatted() -> str:
    """
    Retourne la date actuelle formatée
    
    Returns:
        str: Date formatée (ex: 07 décembre 2024)
    """
    months_fr = {
        1: 'janvier', 2: 'février', 3: 'mars', 4: 'avril',
        5: 'mai', 6: 'juin', 7: 'juillet', 8: 'août',
        9: 'septembre', 10: 'octobre', 11: 'novembre', 12: 'décembre'
    }
    now = datetime.now()
    return f"{now.day:02d} {months_fr[now.month]} {now.year}"

def add_logo_and_header(col1, col2, col3):
    """
    Ajoute le logo et l'en-tête FAO - Logo à gauche, aligné avec le texte
    
    Args:
        col1, col2, col3: Colonnes Streamlit (pas utilisées, gardées pour compatibilité)
    """
    # CSS pour l'en-tête - Suppression totale de l'espace en haut
    st.markdown("""
    <style>
        /* Supprimer complètement l'espace au-dessus */
        .main .block-container {
            padding-top: 0rem !important;
            padding-bottom: 1rem !important;
        }
        
        .main > div:first-child {
            padding-top: 0 !important;
            margin-top: 0 !important;
        }
        
        /* Supprimer l'espace au-dessus de l'image */
        .main img {
            margin-top: 0 !important;
        }
        
        /* Bloc de titre aligné à gauche */
        .fao-title-block h1 {
            font-size: 1.8rem !important;
            font-weight: bold !important;
            color: #0077B6 !important;
            margin: 5px 0 3px 0 !important;
            padding: 0 !important;
            line-height: 1.2 !important;
        }
        
        .fao-title-block p {
            font-size: 0.95rem !important;
            margin: 0 !important;
            padding: 0 !important;
            line-height: 1.3 !important;
            color: #333 !important;
        }
        
        /* Section date à droite */
        .fao-date-section {
            text-align: right;
        }
        
        .fao-date-section p {
            margin: 2px 0 !important;
            padding: 0 !important;
            line-height: 1.2 !important;
        }
        
        .fao-date-label {
            font-size: 0.85rem !important;
            color: #666 !important;
        }
        
        .fao-date-value {
            font-size: 1.2rem !important;
            font-weight: bold !important;
            color: #0077B6 !important;
        }
    </style>
    """, unsafe_allow_html=True)
    
    # Structure : Logo + Titre à gauche | Date à droite
    col_main, col_date = st.columns([6, 2])
    
    with col_main:
        # Logo aligné à gauche avec bonne dimension
        st.image(config.FAO_LOGO_URL, width=120)
        
        # Titre et zone alignés à gauche (sous le logo)
        st.markdown(
            f"""
            <div class="fao-title-block">
                <h1>{config.APP_TITLE.upper()}</h1>
                <p><b>Zone d'Intervention :</b> {config.INTERVENTION_ZONE}</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    with col_date:
        # Date à droite, alignée en haut
        st.markdown("<br>", unsafe_allow_html=True)  # Petit espace pour aligner avec le titre
        st.markdown(
            f"""
            <div class="fao-date-section">
                <p class="fao-date-label">📅 <b>Date du Rapport</b></p>
                <p class="fao-date-value">{get_current_date_formatted()}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

def add_footer():
    """Ajoute un pied de page avec copyright"""
    footer_html = f"""
    <style>
    .footer {{
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        background-color: #f0f2f6;
        color: #888888;
        text-align: center;
        padding: 5px 0;
        font-size: 0.8rem;
        z-index: 10;
        border-top: 1px solid #e0e0e0;
    }}
    </style>
    <div class="footer">
        <p>{config.COPYRIGHT_TEXT}</p>
    </div>
    """
    st.markdown(footer_html, unsafe_allow_html=True)

def create_download_link(df: pd.DataFrame, filename: str, link_text: str) -> str:
    """
    Crée un lien de téléchargement pour un DataFrame
    
    Args:
        df: DataFrame à télécharger
        filename: Nom du fichier
        link_text: Texte du lien
        
    Returns:
        str: HTML du lien de téléchargement
    """
    csv = df.to_csv(index=False, encoding='utf-8-sig')
    b64 = base64.b64encode(csv.encode()).decode()
    href = f'<a href="data:file/csv;base64,{b64}" download="{filename}">{link_text}</a>'
    return href

@st.cache_data(ttl=600)
def get_cached_projects_data() -> pd.DataFrame:
    """
    Récupère les données des projets avec cache (10 minutes)
    
    Returns:
        pd.DataFrame: DataFrame des projets
    """
    return load_projects_data()

def clear_cache():
    """Efface le cache Streamlit"""
    st.cache_data.clear()

def show_success_message(message: str):
    """Affiche un message de succès"""
    st.success(f"✅ {message}")

def show_error_message(message: str):
    """Affiche un message d'erreur"""
    st.error(f"❌ {message}")

def show_warning_message(message: str):
    """Affiche un message d'avertissement"""
    st.warning(f"⚠️ {message}")

def show_info_message(message: str):
    """Affiche un message d'information"""
    st.info(f"ℹ️ {message}")

def apply_custom_css():
    """Applique des styles CSS personnalisés pour l'application"""
    st.markdown("""
    <style>
    /* Supprimer complètement l'espace en haut de la page */
    .main .block-container {
        padding-top: 0rem !important;
        padding-bottom: 1rem;
    }
    
    /* Forcer la suppression du padding en haut */
    .main > div {
        padding-top: 0 !important;
    }
    
    /* Supprimer l'espace au-dessus du premier élément */
    .element-container:first-child {
        margin-top: 0 !important;
    }
    
    /* Amélioration générale de l'interface */
    .main {
        background-color: #f8f9fa;
    }
    
    /* Style des métriques KPI */
    [data-testid="stMetricValue"] {
        font-size: 2rem;
        font-weight: bold;
        color: #0077B6;
    }
    
    /* Style des boutons principaux */
    .stButton>button {
        background-color: #0077B6;
        color: white;
        border-radius: 5px;
        border: none;
        padding: 0.5rem 1rem;
        font-weight: bold;
        transition: all 0.3s;
    }
    
    .stButton>button:hover {
        background-color: #00B4D8;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
    
    /* Style des titres de section */
    h1, h2, h3 {
        color: #0077B6;
    }
    
    /* Style des cartes */
    .stDataFrame {
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    /* Style de la barre latérale */
    [data-testid="stSidebar"] {
        background-color: #f0f2f6;
    }
    
    /* Amélioration des formulaires */
    .stTextInput>div>div>input {
        border-radius: 5px;
        border: 1px solid #ddd;
        padding: 0.5rem;
    }
    
    /* Style des alertes */
    .stAlert {
        border-radius: 5px;
        padding: 1rem;
    }
    
    /* Espacement et séparateurs */
    hr {
        margin: 1rem 0;
        border: none;
        border-top: 2px solid #e0e0e0;
    }
    </style>
    """, unsafe_allow_html=True)

def get_sector_color(sector: str) -> str:
    """
    Retourne la couleur associée à un secteur
    
    Args:
        sector: Nom du secteur
        
    Returns:
        str: Couleur du secteur
    """
    return config.COLOR_MAP.get(sector, 'gray')

def filter_dataframe(df: pd.DataFrame, sector: str = 'All', 
                     project_type: str = 'All', status: str = 'All') -> pd.DataFrame:
    """
    Filtre le DataFrame selon les critères
    
    Args:
        df: DataFrame à filtrer
        sector: Secteur à filtrer
        project_type: Type de projet à filtrer
        status: Statut à filtrer
        
    Returns:
        pd.DataFrame: DataFrame filtré
    """
    df_filtered = df.copy()
    
    if sector != 'All':
        df_filtered = df_filtered[df_filtered['sector_name'] == sector]
    if project_type != 'All':
        df_filtered = df_filtered[df_filtered['type_name'] == project_type]
    if status != 'All':
        df_filtered = df_filtered[df_filtered['status'] == status]
    
    return df_filtered

def export_to_csv(df: pd.DataFrame, filename: Optional[str] = None) -> bytes:
    """
    Exporte un DataFrame en CSV
    
    Args:
        df: DataFrame à exporter
        filename: Nom du fichier (optionnel)
        
    Returns:
        bytes: Données CSV encodées
    """
    return df.to_csv(index=False, encoding='utf-8-sig').encode('utf-8-sig')
