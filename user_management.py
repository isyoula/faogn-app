"""
Module de gestion des utilisateurs (Admin uniquement)
"""
import streamlit as st
import pandas as pd
from auth import UserManager
from roles import get_all_roles, get_role_description, can_manage_users
import utils

def render_user_list(user_manager: UserManager):
    """Affiche la liste des utilisateurs"""
    st.subheader("👥 Liste des Utilisateurs")
    
    users_df = user_manager.get_all_users()
    
    if users_df.empty:
        st.warning("Aucun utilisateur trouvé.")
        return
    
    # Formater l'affichage
    users_display = users_df.copy()
    users_display['is_active'] = users_display['is_active'].apply(
        lambda x: "✅ Actif" if x else "❌ Inactif"
    )
    
    # Afficher le tableau
    st.dataframe(
        users_display[['username', 'email', 'role', 'is_active', 'last_login', 'created_at']],
        use_container_width=True,
        column_config={
            'username': 'Nom d\'utilisateur',
            'email': 'Email',
            'role': 'Rôle',
            'is_active': 'Statut',
            'last_login': st.column_config.DatetimeColumn(
                'Dernière connexion',
                format="DD/MM/YYYY HH:mm"
            ),
            'created_at': st.column_config.DatetimeColumn(
                'Date de création',
                format="DD/MM/YYYY"
            )
        },
        hide_index=True
    )

def render_create_user(user_manager: UserManager):
    """Interface de création d'utilisateur"""
    st.subheader("➕ Créer un Nouvel Utilisateur")
    
    with st.form("create_user_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            new_username = st.text_input(
                "Nom d'utilisateur *",
                help="Identifiant unique pour se connecter"
            )
            new_email = st.text_input(
                "Adresse email *",
                help="Email professionnel de l'utilisateur"
            )
        
        with col2:
            new_role = st.selectbox(
                "Rôle *",
                get_all_roles(),
                help="Rôle déterminant les permissions"
            )
            new_password = st.text_input(
                "Mot de passe temporaire *",
                type="password",
                help="L'utilisateur devra le changer lors de sa première connexion"
            )
        
        # Afficher la description du rôle sélectionné
        st.info(f"📋 **Permissions du rôle '{new_role}' :** {get_role_description(new_role)}")
        
        submitted = st.form_submit_button("✅ Créer l'Utilisateur", type="primary")
        
        if submitted:
            if not all([new_username, new_email, new_password, new_role]):
                utils.show_error_message("Tous les champs sont obligatoires.")
            elif len(new_password) < 8:
                utils.show_error_message("Le mot de passe doit contenir au moins 8 caractères.")
            else:
                success, message = user_manager.create_user(
                    username=new_username,
                    email=new_email,
                    password=new_password,
                    role=new_role
                )
                
                if success:
                    utils.show_success_message(message)
                    st.rerun()
                else:
                    utils.show_error_message(message)

def render_manage_user(user_manager: UserManager):
    """Interface de gestion d'un utilisateur existant"""
    st.subheader("⚙️ Gérer un Utilisateur Existant")
    
    users_df = user_manager.get_all_users()
    
    if users_df.empty:
        st.warning("Aucun utilisateur à gérer.")
        return
    
    # Sélection de l'utilisateur
    selected_username = st.selectbox(
        "Sélectionner un utilisateur",
        users_df['username'].tolist(),
        key="manage_user_select"
    )
    
    if selected_username:
        user_data = users_df[users_df['username'] == selected_username].iloc[0]
        
        st.markdown("---")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("##### 📝 Informations")
            st.markdown(f"**Username:** {user_data['username']}")
            st.markdown(f"**Email:** {user_data['email']}")
            st.markdown(f"**Rôle:** {user_data['role']}")
            st.markdown(f"**Statut:** {'✅ Actif' if user_data['is_active'] else '❌ Inactif'}")
        
        with col2:
            st.markdown("##### 🔄 Modifier le Rôle")
            new_role = st.selectbox(
                "Nouveau rôle",
                get_all_roles(),
                index=get_all_roles().index(user_data['role']),
                key="change_role"
            )
            
            if st.button("✅ Mettre à Jour le Rôle", use_container_width=True):
                success, message = user_manager.update_user_role(selected_username, new_role)
                if success:
                    utils.show_success_message(message)
                    st.rerun()
                else:
                    utils.show_error_message(message)
        
        with col3:
            st.markdown("##### 🔐 Modifier le Statut")
            current_status = user_data['is_active']
            
            if current_status:
                if st.button("❌ Désactiver le Compte", type="secondary", use_container_width=True):
                    success, message = user_manager.toggle_user_status(selected_username, False)
                    if success:
                        utils.show_success_message(message)
                        st.rerun()
                    else:
                        utils.show_error_message(message)
            else:
                if st.button("✅ Activer le Compte", type="primary", use_container_width=True):
                    success, message = user_manager.toggle_user_status(selected_username, True)
                    if success:
                        utils.show_success_message(message)
                        st.rerun()
                    else:
                        utils.show_error_message(message)

def render_user_stats(user_manager: UserManager):
    """Affiche des statistiques sur les utilisateurs"""
    st.subheader("📊 Statistiques")
    
    users_df = user_manager.get_all_users()
    
    if users_df.empty:
        st.warning("Aucune statistique disponible.")
        return
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Utilisateurs", len(users_df))
    
    with col2:
        active_users = users_df['is_active'].sum()
        st.metric("Comptes Actifs", active_users)
    
    with col3:
        inactive_users = len(users_df) - active_users
        st.metric("Comptes Inactifs", inactive_users)
    
    with col4:
        st.metric("Rôles Différents", users_df['role'].nunique())
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("##### 👥 Utilisateurs par Rôle")
        role_counts = users_df['role'].value_counts().reset_index()
        role_counts.columns = ['Rôle', 'Nombre']
        st.dataframe(role_counts, use_container_width=True, hide_index=True)
    
    with col2:
        st.markdown("##### 🕒 Connexions Récentes")
        recent_logins = users_df[users_df['last_login'].notna()].sort_values('last_login', ascending=False).head(5)
        if not recent_logins.empty:
            st.dataframe(
                recent_logins[['username', 'role', 'last_login']],
                use_container_width=True,
                hide_index=True,
                column_config={
                    'username': 'Utilisateur',
                    'role': 'Rôle',
                    'last_login': st.column_config.DatetimeColumn(
                        'Dernière connexion',
                        format="DD/MM/YYYY HH:mm"
                    )
                }
            )
        else:
            st.info("Aucune connexion récente enregistrée.")

def user_management_page():
    """Page principale de gestion des utilisateurs"""
    # Vérifier les permissions
    if not can_manage_users(st.session_state.role):
        st.error("❌ Vous n'avez pas les permissions nécessaires pour accéder à cette page.")
        st.info("Cette page est réservée aux administrateurs uniquement.")
        st.stop()
    
    # Initialiser le gestionnaire d'utilisateurs
    user_manager = UserManager()
    
    # Titre de la page
    st.title("👥 Gestion des Utilisateurs")
    st.markdown("---")
    
    # Statistiques
    render_user_stats(user_manager)
    
    st.markdown("---")
    
    # Liste des utilisateurs
    render_user_list(user_manager)
    
    st.markdown("---")
    
    # Tabs pour création et gestion
    tab1, tab2 = st.tabs(["➕ Créer un Utilisateur", "⚙️ Gérer un Utilisateur"])
    
    with tab1:
        render_create_user(user_manager)
    
    with tab2:
        render_manage_user(user_manager)

def render_change_password_form(user_manager: UserManager):
    """Formulaire de changement de mot de passe (pour l'utilisateur connecté)"""
    st.subheader("🔐 Changer Votre Mot de Passe")
    
    with st.form("change_password_form"):
        old_password = st.text_input("Ancien mot de passe", type="password")
        new_password = st.text_input("Nouveau mot de passe", type="password")
        confirm_password = st.text_input("Confirmer le nouveau mot de passe", type="password")
        
        submitted = st.form_submit_button("✅ Changer le Mot de Passe", type="primary")
        
        if submitted:
            if not all([old_password, new_password, confirm_password]):
                utils.show_error_message("Tous les champs sont obligatoires.")
            elif new_password != confirm_password:
                utils.show_error_message("Les nouveaux mots de passe ne correspondent pas.")
            elif len(new_password) < 8:
                utils.show_error_message("Le nouveau mot de passe doit contenir au moins 8 caractères.")
            else:
                success, message = user_manager.change_password(
                    st.session_state.username,
                    old_password,
                    new_password
                )
                
                if success:
                    utils.show_success_message(message)
                else:
                    utils.show_error_message(message)
