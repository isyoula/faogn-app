"""
Module du tableau de bord principal avec visualisations
"""
import streamlit as st
import pandas as pd
import folium
from streamlit_folium import folium_static
import altair as alt
import config
import utils
from roles import has_permission, Permission, get_role_description
from auth import logout

def render_sidebar_filters(df: pd.DataFrame):
    """
    Affiche les filtres dans la barre latérale
    
    Args:
        df: DataFrame des projets
        
    Returns:
        tuple: (sector, type, status) sélectionnés
    """
    st.sidebar.markdown("---")
    st.sidebar.header("🎛️ Filtres du Projet")
    
    # Options de filtres
    sectors = ['All'] + sorted(df['sector_name'].unique().tolist())
    types = ['All'] + sorted(df['type_name'].unique().tolist())
    statuses = ['All'] + sorted(df['status'].unique().tolist())
    
    selected_sector = st.sidebar.selectbox('Secteur', sectors, key='filter_sector')
    selected_type = st.sidebar.selectbox('Type de Projet', types, key='filter_type')
    selected_status = st.sidebar.selectbox('Statut', statuses, key='filter_status')
    
    return selected_sector, selected_type, selected_status

def render_user_info():
    """Affiche les informations de l'utilisateur dans la sidebar"""
    st.sidebar.markdown("### 👤 Utilisateur Connecté")
    st.sidebar.markdown(f"**Nom:** `{st.session_state.username}`")
    st.sidebar.markdown(f"**Rôle:** `{st.session_state.role}`")
    
    # Description du rôle
    with st.sidebar.expander("ℹ️ À propos de votre rôle"):
        st.markdown(get_role_description(st.session_state.role))
    
    if st.sidebar.button("🚪 Se Déconnecter", type="primary", use_container_width=True):
        logout()

def render_header():
    """Affiche l'en-tête de l'application"""
    # L'en-tête gère maintenant sa propre mise en page en HTML
    utils.add_logo_and_header(None, None, None)
    st.markdown("---")

def render_kpis(df: pd.DataFrame):
    """
    Affiche les KPIs principaux
    
    Args:
        df: DataFrame filtré des projets
    """
    total_projects = len(df)
    total_budget = df['budget'].sum() if not df.empty else 0
    total_beneficiaries = df['beneficiaries'].sum() if not df.empty else 0
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(
            label="📊 Total Projets",
            value=utils.format_number(total_projects)
        )
    
    with col2:
        st.metric(
            label="💰 Budget Alloué",
            value=utils.format_currency(total_budget)
        )
    
    with col3:
        st.metric(
            label="👥 Bénéficiaires",
            value=utils.format_number(total_beneficiaries)
        )

def render_map(df: pd.DataFrame):
    """
    Affiche la carte interactive des projets
    
    Args:
        df: DataFrame filtré des projets
    """
    st.subheader("🗺️ Carte Interactive des Projets")
    
    if df.empty:
        st.warning("Aucun projet à afficher avec les filtres sélectionnés.")
        return
    
    # Créer la carte centrée sur la Guinée
    m = folium.Map(
        location=[config.GUINEA_CENTER_LAT, config.GUINEA_CENTER_LON],
        zoom_start=config.MAP_ZOOM_START,
        tiles='OpenStreetMap'
    )
    
    # Ajouter les marqueurs pour chaque projet
    for _, row in df.iterrows():
        popup_html = f"""
        <div style="width: 250px; font-family: Arial;">
            <h4 style="color: #0077B6; margin-bottom: 10px;">
                <b>{row['title']}</b>
            </h4>
            <hr style="margin: 5px 0;">
            <p style="margin: 5px 0;">
                <b>Statut:</b> 
                <span style="color: {'green' if row['status'] == 'Ongoing' else 'gray'};">
                    {row['status']}
                </span>
            </p>
            <p style="margin: 5px 0;"><b>Type:</b> {row['type_name']}</p>
            <p style="margin: 5px 0;"><b>Secteur:</b> {row['sector_name']}</p>
            <p style="margin: 5px 0;"><b>Budget:</b> {utils.format_currency(row['budget'])}</p>
            <p style="margin: 5px 0;"><b>Bénéficiaires:</b> {utils.format_number(row['beneficiaries'])}</p>
            <hr style="margin: 5px 0;">
            <p style="margin: 5px 0; font-size: 0.9em; color: #666;">
                {row['description'][:100]}...
            </p>
        </div>
        """
        
        icon_color = utils.get_sector_color(row['sector_name'])
        
        folium.Marker(
            location=[row['latitude'], row['longitude']],
            popup=folium.Popup(folium.IFrame(popup_html, width=270, height=300), max_width=300),
            tooltip=f"{row['title']} - {row['sector_name']}",
            icon=folium.Icon(color=icon_color, icon='info-sign', prefix='glyphicon')
        ).add_to(m)
    
    # Afficher la carte
    folium_static(m, width=1200, height=600)

def render_charts(df: pd.DataFrame):
    """
    Affiche les graphiques d'analyse
    
    Args:
        df: DataFrame filtré des projets
    """
    st.subheader("📈 Analyse des Distributions et Tendances")
    
    if df.empty:
        st.warning("Aucune donnée disponible pour générer les graphiques.")
        return
    
    col1, col2 = st.columns(2)
    
    # Graphique 1: Budget par secteur
    with col1:
        st.markdown("##### 💵 Budget Alloué par Secteur")
        
        df_sector_budget = df.groupby('sector_name')['budget'].sum().reset_index()
        df_sector_budget.columns = ['Secteur', 'Budget']
        df_sector_budget = df_sector_budget.sort_values('Budget', ascending=False)
        
        chart = alt.Chart(df_sector_budget).mark_bar().encode(
            x=alt.X('Budget:Q', 
                   title='Budget Total ($)', 
                   axis=alt.Axis(format='$,.0f')),
            y=alt.Y('Secteur:N', 
                   sort='-x',
                   title='Secteur'),
            color=alt.Color('Secteur:N', 
                          scale=alt.Scale(
                              domain=list(config.COLOR_MAP.keys()),
                              range=list(config.COLOR_MAP.values())
                          ),
                          legend=None),
            tooltip=[
                alt.Tooltip('Secteur:N', title='Secteur'),
                alt.Tooltip('Budget:Q', format='$,.0f', title='Budget')
            ]
        ).properties(
            height=350
        ).configure_axis(
            labelFontSize=12,
            titleFontSize=14
        )
        
        st.altair_chart(chart, use_container_width=True)
    
    # Graphique 2: Tendance temporelle
    with col2:
        st.markdown("##### 📅 Tendance du Budget Cumulatif")
        
        try:
            df_temp = df.copy()
            df_temp['start_date'] = pd.to_datetime(df_temp['start_date'])
            df_temp = df_temp.sort_values('start_date')
            
            # Créer une série temporelle trimestrielle
            df_trend = df_temp.set_index('start_date')['budget'].resample('Q').sum().fillna(0).reset_index()
            df_trend['Budget_Cumul'] = df_trend['budget'].cumsum()
            
            trend_chart = alt.Chart(df_trend).mark_line(
                point=True,
                color='#0077B6'
            ).encode(
                x=alt.X('start_date:T', 
                       title='Période',
                       axis=alt.Axis(format='%Y-%m')),
                y=alt.Y('Budget_Cumul:Q', 
                       title='Budget Cumulatif ($)',
                       axis=alt.Axis(format='$,.0f')),
                tooltip=[
                    alt.Tooltip('start_date:T', title='Période', format='%Y-%m'),
                    alt.Tooltip('Budget_Cumul:Q', format='$,.0f', title='Cumul')
                ]
            ).properties(
                height=350
            ).configure_axis(
                labelFontSize=12,
                titleFontSize=14
            )
            
            st.altair_chart(trend_chart, use_container_width=True)
            
        except Exception as e:
            st.error(f"Erreur lors de la création du graphique temporel: {e}")
    
    # Graphiques supplémentaires en pleine largeur
    st.markdown("---")
    
    col3, col4 = st.columns(2)
    
    # Graphique 3: Distribution par type
    with col3:
        st.markdown("##### 📋 Distribution par Type de Projet")
        
        df_type_count = df['type_name'].value_counts().reset_index()
        df_type_count.columns = ['Type', 'Nombre']
        
        pie_chart = alt.Chart(df_type_count).mark_arc(innerRadius=50).encode(
            theta=alt.Theta('Nombre:Q'),
            color=alt.Color('Type:N', legend=alt.Legend(title="Type de Projet")),
            tooltip=[
                alt.Tooltip('Type:N', title='Type'),
                alt.Tooltip('Nombre:Q', title='Nombre de projets')
            ]
        ).properties(
            height=350
        )
        
        st.altair_chart(pie_chart, use_container_width=True)
    
    # Graphique 4: Statut des projets
    with col4:
        st.markdown("##### ⚡ Statut des Projets")
        
        df_status_budget = df.groupby('status')['budget'].sum().reset_index()
        df_status_budget.columns = ['Statut', 'Budget']
        
        status_chart = alt.Chart(df_status_budget).mark_bar().encode(
            x=alt.X('Statut:N', title='Statut'),
            y=alt.Y('Budget:Q', 
                   title='Budget Total ($)',
                   axis=alt.Axis(format='$,.0f')),
            color=alt.Color('Statut:N',
                          scale=alt.Scale(
                              domain=['Ongoing', 'Completed', 'Planned'],
                              range=['#00B4D8', '#90E0EF', '#FFA500']
                          ),
                          legend=None),
            tooltip=[
                alt.Tooltip('Statut:N', title='Statut'),
                alt.Tooltip('Budget:Q', format='$,.0f', title='Budget')
            ]
        ).properties(
            height=350
        ).configure_axis(
            labelFontSize=12,
            titleFontSize=14
        )
        
        st.altair_chart(status_chart, use_container_width=True)

def render_data_table(df: pd.DataFrame):
    """
    Affiche le tableau des données
    
    Args:
        df: DataFrame filtré des projets
    """
    with st.expander("📋 Voir le Tableau Détaillé des Projets", expanded=False):
        if not df.empty:
            # Formater les colonnes pour l'affichage
            df_display = df.copy()
            df_display['budget'] = df_display['budget'].apply(utils.format_currency)
            df_display['beneficiaries'] = df_display['beneficiaries'].apply(utils.format_number)
            
            st.dataframe(
                df_display,
                use_container_width=True,
                height=400
            )
        else:
            st.info("Aucune donnée à afficher.")

def render_export_section(df: pd.DataFrame, role: str):
    """
    Affiche les options d'export selon le rôle
    
    Args:
        df: DataFrame filtré des projets
        role: Rôle de l'utilisateur
    """
    st.markdown("---")
    st.subheader("📥 Options d'Exportation")
    
    if df.empty:
        st.warning("Aucune donnée à exporter avec les filtres actuels.")
        return
    
    col1, col2, col3 = st.columns(3)
    
    # Export CSV
    if has_permission(role, Permission.EXPORT_CSV_ALL) or has_permission(role, Permission.EXPORT_CSV_FILTERED):
        with col1:
            csv_data = utils.export_to_csv(df)
            st.download_button(
                label="⬇️ Télécharger CSV",
                data=csv_data,
                file_name=f"projets_fao_{utils.get_current_date_formatted().replace(' ', '_')}.csv",
                mime='text/csv',
                use_container_width=True
            )
    else:
        with col1:
            st.button(
                "⬇️ Télécharger CSV",
                disabled=True,
                help="Export CSV non autorisé pour votre rôle",
                use_container_width=True
            )
    
    # Export PNG (graphiques)
    if has_permission(role, Permission.EXPORT_PNG):
        with col2:
            st.button(
                "📊 Exporter Graphiques (PNG)",
                help="Fonctionnalité disponible prochainement",
                use_container_width=True
            )
    else:
        with col2:
            st.button(
                "📊 Exporter Graphiques (PNG)",
                disabled=True,
                help="Export PNG non autorisé pour votre rôle",
                use_container_width=True
            )
    
    # Export PDF
    if has_permission(role, Permission.EXPORT_PDF):
        with col3:
            st.button(
                "📄 Générer Rapport PDF",
                help="Fonctionnalité disponible prochainement",
                use_container_width=True
            )
    else:
        with col3:
            st.button(
                "📄 Générer Rapport PDF",
                disabled=True,
                help="Export PDF non autorisé pour votre rôle",
                use_container_width=True
            )

def main_dashboard():
    """Fonction principale du dashboard"""
    # Appliquer les styles personnalisés
    utils.apply_custom_css()
    
    # Afficher les informations utilisateur dans la sidebar
    render_user_info()
    
    # Charger les données
    with st.spinner("Chargement des données..."):
        df = utils.load_projects_data()
    
    # Afficher les filtres et récupérer les sélections
    selected_sector, selected_type, selected_status = render_sidebar_filters(df)
    
    # Filtrer les données
    df_filtered = utils.filter_dataframe(df, selected_sector, selected_type, selected_status)
    
    # Afficher l'en-tête
    render_header()
    
    # Afficher les KPIs
    render_kpis(df_filtered)
    
    st.markdown("---")
    
    # Afficher la carte
    render_map(df_filtered)
    
    st.markdown("---")
    
    # Afficher les graphiques
    render_charts(df_filtered)
    
    st.markdown("---")
    
    # Afficher le tableau de données
    render_data_table(df_filtered)
    
    # Options d'export
    render_export_section(df_filtered, st.session_state.role)
