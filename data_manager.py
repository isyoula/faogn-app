"""
Module de gestion des données (import, édition, suppression)
Accessible uniquement aux Admin et Data Manager
"""
import streamlit as st
import pandas as pd
import config
import utils
from roles import has_permission, Permission

def render_data_import():
    """Interface d'importation de données CSV"""
    st.header("📁 1. Importer de Nouvelles Données")
    
    st.markdown("""
    Téléchargez un fichier CSV contenant les données des projets. 
    Le fichier doit contenir les colonnes suivantes :
    """)
    
    with st.expander("📋 Colonnes Requises"):
        for i, col in enumerate(config.REQUIRED_PROJECT_COLUMNS, 1):
            st.markdown(f"{i}. `{col}`")
    
    uploaded_file = st.file_uploader(
        "Choisissez un fichier CSV",
        type=["csv"],
        help="Format CSV avec encodage UTF-8"
    )
    
    if uploaded_file is not None:
        try:
            # Lire le fichier
            new_df = pd.read_csv(uploaded_file)
            
            # Valider le DataFrame
            is_valid, message = utils.validate_projects_dataframe(new_df)
            
            if is_valid:
                # Afficher un aperçu
                st.success("✅ Fichier valide ! Aperçu des données :")
                st.dataframe(new_df.head(10), use_container_width=True)
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.metric("Nombre de projets", len(new_df))
                
                with col2:
                    st.metric("Budget total", utils.format_currency(new_df['budget'].sum()))
                
                # Confirmer l'import
                if st.button("✅ Confirmer et Importer", type="primary"):
                    if utils.save_projects_data(new_df):
                        st.session_state.df_projets = new_df
                        utils.clear_cache()  # Effacer le cache
                        utils.show_success_message("Données importées avec succès !")
                        st.rerun()
                    else:
                        utils.show_error_message("Erreur lors de la sauvegarde des données.")
            else:
                utils.show_error_message(f"Fichier invalide : {message}")
                
        except Exception as e:
            utils.show_error_message(f"Erreur lors de la lecture du fichier : {e}")

def render_data_editor():
    """Interface d'édition des données existantes"""
    st.header("✏️ 2. Modifier les Données Actuelles")
    
    st.info("""
    💡 **Instructions :**
    - Double-cliquez sur une cellule pour la modifier
    - Utilisez les icônes à droite pour ajouter/supprimer des lignes
    - Cliquez sur "Sauvegarder" pour enregistrer vos modifications
    """)
    
    # Charger les données
    if 'df_projets' not in st.session_state:
        st.session_state.df_projets = utils.load_projects_data()
    
    # Préparer les données pour l'édition
    df_to_edit = st.session_state.df_projets.copy()
    
    # Convertir start_date en datetime si ce n'est pas déjà fait
    if 'start_date' in df_to_edit.columns:
        df_to_edit['start_date'] = pd.to_datetime(df_to_edit['start_date'], errors='coerce')
    
    # Éditeur de données
    edited_df = st.data_editor(
        df_to_edit,
        num_rows="dynamic",
        use_container_width=True,
        height=500,
        column_config={
            "project_id": st.column_config.NumberColumn(
                "ID Projet",
                help="Identifiant unique du projet",
                format="%d"
            ),
            "title": st.column_config.TextColumn(
                "Titre",
                help="Nom du projet",
                max_chars=200
            ),
            "budget": st.column_config.NumberColumn(
                "Budget ($)",
                help="Budget alloué en dollars",
                format="$%.0f"
            ),
            "beneficiaries": st.column_config.NumberColumn(
                "Bénéficiaires",
                help="Nombre de bénéficiaires",
                format="%d"
            ),
            "latitude": st.column_config.NumberColumn(
                "Latitude",
                help="Coordonnée géographique",
                format="%.4f"
            ),
            "longitude": st.column_config.NumberColumn(
                "Longitude",
                help="Coordonnée géographique",
                format="%.4f"
            ),
            "start_date": st.column_config.DateColumn(
                "Date de Début",
                help="Date de démarrage du projet",
                format="YYYY-MM-DD"
            ),
            "sector_name": st.column_config.SelectboxColumn(
                "Secteur",
                help="Secteur d'intervention",
                options=list(config.COLOR_MAP.keys())
            ),
            "status": st.column_config.SelectboxColumn(
                "Statut",
                help="Statut actuel du projet",
                options=["Ongoing", "Completed", "Planned"]
            ),
            "description": st.column_config.TextColumn(
                "Description",
                help="Description détaillée du projet",
                max_chars=500
            )
        },
        key="data_editor"
    )
    
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 1, 2])
    
    with col1:
        if st.button("💾 Sauvegarder les Modifications", type="primary", use_container_width=True):
            # Préparer les données pour la sauvegarde
            df_to_save = edited_df.copy()
            
            # Convertir start_date en string format YYYY-MM-DD pour la sauvegarde
            if 'start_date' in df_to_save.columns:
                df_to_save['start_date'] = pd.to_datetime(df_to_save['start_date']).dt.strftime('%Y-%m-%d')
            
            # Valider les données
            is_valid, message = utils.validate_projects_dataframe(df_to_save)
            
            if is_valid:
                if utils.save_projects_data(df_to_save):
                    st.session_state.df_projets = df_to_save
                    utils.clear_cache()
                    utils.show_success_message("Données sauvegardées avec succès !")
                    st.rerun()
                else:
                    utils.show_error_message("Erreur lors de la sauvegarde.")
            else:
                utils.show_error_message(f"Données invalides : {message}")
    
    with col2:
        if st.button("🔄 Réinitialiser", use_container_width=True):
            st.session_state.df_projets = utils.load_projects_data()
            st.rerun()
    
    with col3:
        st.caption("⚠️ N'oubliez pas de sauvegarder vos modifications avant de quitter.")

def render_data_stats():
    """Affiche des statistiques sur les données"""
    st.header("📊 3. Statistiques des Données")
    
    df = utils.load_projects_data()
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Projets", len(df))
    
    with col2:
        st.metric("Budget Total", utils.format_currency(df['budget'].sum()))
    
    with col3:
        st.metric("Bénéficiaires Totaux", utils.format_number(df['beneficiaries'].sum()))
    
    with col4:
        st.metric("Secteurs", df['sector_name'].nunique())
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("##### 🏷️ Projets par Secteur")
        sector_counts = df['sector_name'].value_counts().reset_index()
        sector_counts.columns = ['Secteur', 'Nombre']
        st.dataframe(sector_counts, use_container_width=True, hide_index=True)
    
    with col2:
        st.markdown("##### 📈 Projets par Statut")
        status_counts = df['status'].value_counts().reset_index()
        status_counts.columns = ['Statut', 'Nombre']
        st.dataframe(status_counts, use_container_width=True, hide_index=True)

def render_bulk_operations():
    """Interface pour les opérations en masse"""
    st.header("⚙️ 4. Opérations en Masse")
    
    df = utils.load_projects_data()
    
    tab1, tab2 = st.tabs(["🗑️ Suppression Multiple", "📋 Export Données Brutes"])
    
    with tab1:
        st.markdown("##### Supprimer des Projets par Critères")
        
        col1, col2 = st.columns(2)
        
        with col1:
            delete_by = st.selectbox(
                "Critère de suppression",
                ["Secteur", "Statut", "Type"],
                key="delete_by"
            )
        
        with col2:
            if delete_by == "Secteur":
                options = df['sector_name'].unique().tolist()
            elif delete_by == "Statut":
                options = df['status'].unique().tolist()
            else:
                options = df['type_name'].unique().tolist()
            
            delete_value = st.selectbox(
                f"Sélectionner {delete_by}",
                options,
                key="delete_value"
            )
        
        # Afficher les projets qui seront supprimés
        if delete_by == "Secteur":
            to_delete = df[df['sector_name'] == delete_value]
        elif delete_by == "Statut":
            to_delete = df[df['status'] == delete_value]
        else:
            to_delete = df[df['type_name'] == delete_value]
        
        st.warning(f"⚠️ {len(to_delete)} projet(s) sera(ont) supprimé(s)")
        
        if len(to_delete) > 0:
            with st.expander("Voir les projets à supprimer"):
                st.dataframe(to_delete[['project_id', 'title', 'sector_name', 'status']], 
                           use_container_width=True)
            
            if st.button("🗑️ Confirmer la Suppression", type="secondary"):
                df_remaining = df[~df.index.isin(to_delete.index)]
                if utils.save_projects_data(df_remaining):
                    st.session_state.df_projets = df_remaining
                    utils.clear_cache()
                    utils.show_success_message(f"{len(to_delete)} projet(s) supprimé(s)")
                    st.rerun()
    
    with tab2:
        st.markdown("##### Exporter Toutes les Données")
        st.info("Export complet de la base de données des projets")
        
        csv_data = utils.export_to_csv(df)
        st.download_button(
            label="⬇️ Télécharger Base Complète (CSV)",
            data=csv_data,
            file_name=f"base_complete_projets_fao_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime='text/csv',
            use_container_width=True
        )

def data_management_page():
    """Page principale de gestion des données"""
    # Vérifier les permissions
    if not has_permission(st.session_state.role, Permission.EDIT_DATA):
        st.error("❌ Vous n'avez pas les permissions nécessaires pour accéder à cette page.")
        st.info("Cette page est réservée aux administrateurs et gestionnaires de données.")
        st.stop()
    
    # Titre de la page
    st.title("🗃️ Gestion des Données du Projet")
    st.markdown("---")
    
    # Interface d'import
    render_data_import()
    
    st.markdown("---")
    
    # Interface d'édition
    render_data_editor()
    
    st.markdown("---")
    
    # Statistiques
    render_data_stats()
    
    st.markdown("---")
    
    # Opérations en masse
    if has_permission(st.session_state.role, Permission.DELETE_DATA):
        render_bulk_operations()
