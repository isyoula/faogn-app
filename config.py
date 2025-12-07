"""
Configuration globale de l'application FAO Project Tracker
"""
import os

# === CONFIGURATION DE L'APPLICATION ===
APP_TITLE = "Portail de Suivi des Projets FAO"
APP_ICON = ""
PAGE_LAYOUT = "wide"
INTERVENTION_ZONE = "Guinée"

# === COORDONNÉES GÉOGRAPHIQUES (CENTRAGE GUINÉE) ===
GUINEA_CENTER_LAT = 10.0
GUINEA_CENTER_LON = -10.0
MAP_ZOOM_START = 7

# === COULEURS PAR SECTEUR ===
COLOR_MAP = {
    'Crops': 'green',
    'Fisheries': 'blue', 
    'Forestry': 'darkgreen',
    'Livestock': 'orange',
    'Nutrition': 'purple',
    'Other': 'gray'
}

# === STYLES ET THÈME ===
FAO_PRIMARY_COLOR = "#0077B6"
FAO_SECONDARY_COLOR = "#00B4D8"
FAO_SUCCESS_COLOR = "#90E0EF"
FAO_WARNING_COLOR = "#FFA500"
FAO_DANGER_COLOR = "#DC3545"

# === CHEMINS DES FICHIERS ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
USERS_DB_PATH = os.path.join(DATA_DIR, "users.csv")
PROJECTS_DB_PATH = os.path.join(DATA_DIR, "projects.csv")
EXPORTS_DIR = os.path.join(BASE_DIR, "exports")

# Créer les répertoires s'ils n'existent pas
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(ASSETS_DIR, exist_ok=True)
os.makedirs(EXPORTS_DIR, exist_ok=True)

# === LOGO FAO ===
# Logo local (prioritaire)
FAO_LOGO_LOCAL_PNG = os.path.join(BASE_DIR, "assets", "fao_logo.png")
FAO_LOGO_LOCAL_SVG = os.path.join(BASE_DIR, "assets", "fao_logo.svg")

# URL alternatives si le logo local n'existe pas
FAO_LOGO_URL_ALTERNATIVES = [
    "https://upload.wikimedia.org/wikipedia/commons/thumb/d/db/FAO_logo.svg/300px-FAO_logo.svg.png",
    "https://www.fao.org/images/default-source/logos/fao-logo.png"
]

# Logo à utiliser (local PNG > local SVG > URL)
if os.path.exists(FAO_LOGO_LOCAL_PNG):
    FAO_LOGO_URL = FAO_LOGO_LOCAL_PNG
elif os.path.exists(FAO_LOGO_LOCAL_SVG):
    FAO_LOGO_URL = FAO_LOGO_LOCAL_SVG
else:
    FAO_LOGO_URL = FAO_LOGO_URL_ALTERNATIVES[0]

# === CONTACT SUPPORT ===
SUPPORT_EMAIL = "ibrahima.youla@fao.org"
SUPPORT_NAME = "Ibrahima Youla"

# === COPYRIGHT ===
COPYRIGHT_TEXT = "Copyright © 2024 FAO - Ibrahima Youla. Tous droits réservés."

# === DONNÉES INITIALES (SIMULATION) ===
INITIAL_PROJECTS_DATA = {
    'project_id': [1, 2, 3, 4, 5, 6, 7],
    'title': [
        'Résilience Agricole', 
        'Pêche Durable', 
        'Gestion Forêts', 
        'Sécurité Alimentaire', 
        'Assistance Vétérinaire', 
        'Eau pour les Cultures', 
        'Nouveaux Semis'
    ],
    'sector_name': ['Crops', 'Fisheries', 'Forestry', 'Crops', 'Livestock', 'Crops', 'Crops'],
    'type_name': [
        'Development', 
        'Technical Assistance', 
        'Development', 
        'Emergency', 
        'Emergency', 
        'Development', 
        'Technical Assistance'
    ],
    'status': ['Ongoing', 'Completed', 'Ongoing', 'Ongoing', 'Completed', 'Ongoing', 'Completed'],
    'budget': [500000, 150000, 800000, 300000, 100000, 650000, 200000],
    'beneficiaries': [10000, 3000, 15000, 5000, 2000, 12000, 4000],
    'start_date': [
        '2023-01-15', 
        '2023-03-01', 
        '2023-06-20', 
        '2024-01-10', 
        '2024-02-28', 
        '2024-05-10', 
        '2024-07-01'
    ],
    'latitude': [10.5, 9.8, 11.0, 9.0, 10.2, 11.5, 8.5],
    'longitude': [-9.0, -13.0, -10.5, -11.5, -12.0, -9.5, -10.0],
    'description': [
        "Renforcement de la résilience des communautés agricoles face aux changements climatiques",
        "Promotion de pratiques de pêche durables pour préserver les ressources halieutiques",
        "Gestion durable des forêts et reboisement des zones dégradées",
        "Programme d'urgence pour la sécurité alimentaire des populations vulnérables",
        "Services vétérinaires pour la santé du cheptel et prévention des maladies",
        "Systèmes d'irrigation pour améliorer la productivité agricole",
        "Distribution de semences améliorées et formation des agriculteurs"
    ]
}

# === COLONNES REQUISES POUR LES PROJETS ===
REQUIRED_PROJECT_COLUMNS = [
    'project_id', 'title', 'sector_name', 'type_name', 'status', 
    'budget', 'beneficiaries', 'start_date', 'latitude', 'longitude', 'description'
]

# === CONFIGURATION DES EXPORTS ===
EXPORT_CONFIG = {
    'csv_encoding': 'utf-8-sig',
    'date_format': '%Y-%m-%d',
    'float_format': '%.2f'
}
