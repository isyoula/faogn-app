"""
Application Streamlit principale - Portail de Suivi des Projets FAO
Version sécurisée avec authentification et gestion des rôles
"""
import streamlit as st
import config
import utils
from auth import UserManager, init_session_state
from dashboard import main_dashboard
from data_manager import data_management_page
from user_management import user_management_page, render_change_password_form
from roles import can_manage_users, can_edit_data

# Configuration de la page
st.set_page_config(
    page_title=config.APP_TITLE,
    page_icon=config.APP_ICON,
    layout=config.PAGE_LAYOUT,
    initial_sidebar_state="expanded"
)

# Initialiser la session
init_session_state()

# Ajouter le pied de page
utils.add_footer()

def login_page():
    """Page de connexion"""
    # Affichage du logo dans la sidebar
    st.sidebar.image(config.FAO_LOGO_URL, width=150)
    st.sidebar.markdown("---")
    
    # Description de l'application
    st.sidebar.markdown("""
    ### À Propos
    
    Ce portail est dédié au suivi et à l'analyse des **projets d'intervention** 
    de la **FAO** en **Guinée**.
    
    **Fonctionnalités :**
    - 📊 Visualisation cartographique
    - 📈 Analyse des tendances
    - 🗃️ Gestion des données
    - 👥 Gestion multi-rôles
    - 📥 Exportation sécurisée
    """)
    
    st.sidebar.markdown("---")
    
    # Contact support
    st.sidebar.markdown("##### 🆘 Support")
    st.sidebar.markdown(f"**Contact :** {config.SUPPORT_EMAIL}")
    
    # Formulaire de connexion
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.image(config.FAO_LOGO_URL, width=200)
        st.title("🔐 Connexion")
        st.markdown("---")
        
        with st.form("login_form"):
            st.markdown("##### Entrez vos identifiants")
            
            username = st.text_input(
                "Nom d'utilisateur / Email",
                placeholder="admin ou ibrahima.youla@fao.org"
            )
            password = st.text_input(
                "Mot de passe",
                type="password",
                placeholder="••••••••"
            )
            
            submitted = st.form_submit_button("🔓 Se Connecter", type="primary", use_container_width=True)
            
            if submitted:
                if not username or not password:
                    st.error("❌ Veuillez remplir tous les champs.")
                else:
                    with st.spinner("Vérification en cours..."):
                        user_manager = UserManager()
                        success, result = user_manager.authenticate(username, password)
                        
                        if success:
                            # Connexion réussie
                            st.session_state.logged_in = True
                            st.session_state.username = result['username']
                            st.session_state.email = result['email']
                            st.session_state.role = result['role']
                            st.success(f"✅ Bienvenue, {result['username']} !")
                            st.rerun()
                        else:
                            if result and 'error' in result:
                                st.error(f"❌ {result['error']}")
                            else:
                                st.error("❌ Identifiants incorrects.")
        
        # Informations de connexion pour la démo
        with st.expander("ℹ️ Comptes de démonstration"):
            st.markdown("""
            **Admin :**
            - Username: `admin`
            - Password: `AdminFAO2024!`
            
            **Data Manager :**
            - Username: `ibrahima.youla@fao.org`
            - Password: `DataManager2024!`
            
            **Chef de Projet :**
            - Username: `chef_projet`
            - Password: `ChefProjet2024!`
            
            **Partenaire :**
            - Username: `partenaire`
            - Password: `Partenaire2024!`
            """)

def main_app():
    """Application principale (après authentification)"""
    # Appliquer les styles CSS
    utils.apply_custom_css()
    
    # Menu de navigation dans la sidebar
    st.sidebar.title(f"{config.APP_ICON} {config.APP_TITLE}")
    st.sidebar.markdown("---")
    
    # Navigation selon le rôle
    pages = ["📊 Dashboard"]
    
    # Ajouter "Gestion des Données" si l'utilisateur a les permissions
    if can_edit_data(st.session_state.role):
        pages.append("🗃️ Gestion des Données")
    
    # Ajouter "Gestion des Utilisateurs" si l'utilisateur est Admin
    if can_manage_users(st.session_state.role):
        pages.append("👥 Gestion des Utilisateurs")
    
    # Ajouter "Mon Compte" pour tous
    pages.append("⚙️ Mon Compte")
    
    # Sélection de la page
    selected_page = st.sidebar.radio(
        "Navigation",
        pages,
        key="main_navigation"
    )
    
    # Afficher la page sélectionnée
    if selected_page == "📊 Dashboard":
        main_dashboard()
    
    elif selected_page == "🗃️ Gestion des Données":
        data_management_page()
    
    elif selected_page == "👥 Gestion des Utilisateurs":
        user_management_page()
    
    elif selected_page == "⚙️ Mon Compte":
        render_account_page()

def render_account_page():
    """Page de gestion du compte utilisateur"""
    st.title("⚙️ Mon Compte")
    st.markdown("---")
    
    # Informations du compte
    st.subheader("📋 Informations du Compte")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"**Nom d'utilisateur :** `{st.session_state.username}`")
        st.markdown(f"**Email :** `{st.session_state.email}`")
    
    with col2:
        st.markdown(f"**Rôle :** `{st.session_state.role}`")
    
    st.markdown("---")
    
    # Changement de mot de passe
    user_manager = UserManager()
    render_change_password_form(user_manager)
    
    st.markdown("---")
    
    # Informations sur le rôle
    st.subheader("ℹ️ Permissions de Votre Rôle")
    from roles import get_role_description, get_role_permissions
    
    st.info(get_role_description(st.session_state.role))
    
    with st.expander("Voir les permissions détaillées"):
        permissions = get_role_permissions(st.session_state.role)
        for i, perm in enumerate(permissions, 1):
            st.markdown(f"{i}. `{perm}`")

# Point d'entrée principal
if __name__ == "__main__":
    if st.session_state.logged_in:
        main_app()
    else:
        login_page()
