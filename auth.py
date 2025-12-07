"""
Module d'authentification et gestion des utilisateurs
Utilise bcrypt pour le hachage sécurisé des mots de passe
"""
import pandas as pd
import bcrypt
import streamlit as st
from pathlib import Path
from typing import Optional, Tuple, Dict
import config
from roles import get_all_roles

class UserManager:
    """Gestionnaire des utilisateurs et de l'authentification"""
    
    def __init__(self, users_db_path: str = config.USERS_DB_PATH):
        """
        Initialise le gestionnaire d'utilisateurs
        
        Args:
            users_db_path: Chemin vers le fichier CSV des utilisateurs
        """
        self.users_db_path = users_db_path
        self._initialize_users_db()
    
    def _initialize_users_db(self):
        """Initialise la base de données des utilisateurs si elle n'existe pas"""
        if not Path(self.users_db_path).exists():
            # Créer les utilisateurs par défaut avec mots de passe hashés
            initial_users = pd.DataFrame({
                'username': ['admin', 'ibrahima.youla@fao.org', 'chef_projet', 'partenaire'],
                'password_hash': [
                    self._hash_password('AdminFAO2024!'),
                    self._hash_password('DataManager2024!'),
                    self._hash_password('ChefProjet2024!'),
                    self._hash_password('Partenaire2024!')
                ],
                'email': [
                    'admin@fao.org',
                    'ibrahima.youla@fao.org',
                    'chef@fao.org',
                    'partenaire@fao.org'
                ],
                'role': ['Admin', 'Data Manager', 'Chef de Projet', 'Partenaire'],
                'is_active': [True, True, True, True],
                'created_at': [pd.Timestamp.now()] * 4,
                'last_login': [None] * 4
            })
            initial_users.to_csv(self.users_db_path, index=False, encoding='utf-8-sig')
    
    def _hash_password(self, password: str) -> str:
        """
        Hash un mot de passe avec bcrypt
        
        Args:
            password: Mot de passe en clair
            
        Returns:
            str: Hash du mot de passe
        """
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
        return hashed.decode('utf-8')
    
    def _verify_password(self, password: str, password_hash: str) -> bool:
        """
        Vérifie si un mot de passe correspond au hash
        
        Args:
            password: Mot de passe en clair
            password_hash: Hash à vérifier
            
        Returns:
            bool: True si le mot de passe est correct
        """
        try:
            return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))
        except Exception:
            return False
    
    def authenticate(self, username: str, password: str) -> Tuple[bool, Optional[Dict]]:
        """
        Authentifie un utilisateur
        
        Args:
            username: Nom d'utilisateur ou email
            password: Mot de passe en clair
            
        Returns:
            Tuple[bool, Optional[Dict]]: (succès, données_utilisateur)
        """
        try:
            users_df = pd.read_csv(self.users_db_path)
            
            # Chercher l'utilisateur (par username ou email)
            user = users_df[
                (users_df['username'] == username) | 
                (users_df['email'] == username)
            ]
            
            if user.empty:
                return False, None
            
            user_data = user.iloc[0].to_dict()
            
            # Vérifier si le compte est actif
            if not user_data['is_active']:
                return False, {'error': 'Compte désactivé. Contactez l\'administrateur.'}
            
            # Vérifier le mot de passe
            if self._verify_password(password, user_data['password_hash']):
                # Mettre à jour la date de dernière connexion
                users_df.loc[user.index[0], 'last_login'] = pd.Timestamp.now()
                users_df.to_csv(self.users_db_path, index=False, encoding='utf-8-sig')
                
                return True, {
                    'username': user_data['username'],
                    'email': user_data['email'],
                    'role': user_data['role']
                }
            
            return False, None
            
        except Exception as e:
            st.error(f"Erreur lors de l'authentification: {e}")
            return False, None
    
    def create_user(self, username: str, email: str, password: str, role: str) -> Tuple[bool, str]:
        """
        Crée un nouvel utilisateur
        
        Args:
            username: Nom d'utilisateur
            email: Adresse email
            password: Mot de passe en clair
            role: Rôle de l'utilisateur
            
        Returns:
            Tuple[bool, str]: (succès, message)
        """
        try:
            users_df = pd.read_csv(self.users_db_path)
            
            # Vérifier si l'utilisateur existe déjà
            if username in users_df['username'].values or email in users_df['email'].values:
                return False, "Un utilisateur avec ce nom ou cet email existe déjà."
            
            # Vérifier que le rôle est valide
            if role not in get_all_roles():
                return False, f"Rôle invalide. Choisissez parmi : {', '.join(get_all_roles())}"
            
            # Créer le nouvel utilisateur
            new_user = pd.DataFrame({
                'username': [username],
                'password_hash': [self._hash_password(password)],
                'email': [email],
                'role': [role],
                'is_active': [False],  # Par défaut, le compte est inactif jusqu'à validation
                'created_at': [pd.Timestamp.now()],
                'last_login': [None]
            })
            
            users_df = pd.concat([users_df, new_user], ignore_index=True)
            users_df.to_csv(self.users_db_path, index=False, encoding='utf-8-sig')
            
            return True, f"Utilisateur '{username}' créé avec succès. Le compte doit être activé par un administrateur."
            
        except Exception as e:
            return False, f"Erreur lors de la création de l'utilisateur: {e}"
    
    def change_password(self, username: str, old_password: str, new_password: str) -> Tuple[bool, str]:
        """
        Change le mot de passe d'un utilisateur
        
        Args:
            username: Nom d'utilisateur
            old_password: Ancien mot de passe
            new_password: Nouveau mot de passe
            
        Returns:
            Tuple[bool, str]: (succès, message)
        """
        try:
            users_df = pd.read_csv(self.users_db_path)
            user_idx = users_df[users_df['username'] == username].index
            
            if user_idx.empty:
                return False, "Utilisateur introuvable."
            
            user_data = users_df.loc[user_idx[0]]
            
            # Vérifier l'ancien mot de passe
            if not self._verify_password(old_password, user_data['password_hash']):
                return False, "Ancien mot de passe incorrect."
            
            # Mettre à jour le mot de passe
            users_df.loc[user_idx[0], 'password_hash'] = self._hash_password(new_password)
            users_df.to_csv(self.users_db_path, index=False, encoding='utf-8-sig')
            
            return True, "Mot de passe modifié avec succès."
            
        except Exception as e:
            return False, f"Erreur lors du changement de mot de passe: {e}"
    
    def toggle_user_status(self, username: str, is_active: bool) -> Tuple[bool, str]:
        """
        Active ou désactive un compte utilisateur
        
        Args:
            username: Nom d'utilisateur
            is_active: True pour activer, False pour désactiver
            
        Returns:
            Tuple[bool, str]: (succès, message)
        """
        try:
            users_df = pd.read_csv(self.users_db_path)
            user_idx = users_df[users_df['username'] == username].index
            
            if user_idx.empty:
                return False, "Utilisateur introuvable."
            
            users_df.loc[user_idx[0], 'is_active'] = is_active
            users_df.to_csv(self.users_db_path, index=False, encoding='utf-8-sig')
            
            status = "activé" if is_active else "désactivé"
            return True, f"Compte '{username}' {status} avec succès."
            
        except Exception as e:
            return False, f"Erreur lors de la modification du statut: {e}"
    
    def get_all_users(self) -> pd.DataFrame:
        """
        Récupère la liste de tous les utilisateurs (sans les mots de passe)
        
        Returns:
            pd.DataFrame: DataFrame des utilisateurs
        """
        try:
            users_df = pd.read_csv(self.users_db_path)
            # Ne pas exposer les mots de passe hashés
            return users_df.drop(columns=['password_hash'])
        except Exception as e:
            st.error(f"Erreur lors de la récupération des utilisateurs: {e}")
            return pd.DataFrame()
    
    def update_user_role(self, username: str, new_role: str) -> Tuple[bool, str]:
        """
        Met à jour le rôle d'un utilisateur
        
        Args:
            username: Nom d'utilisateur
            new_role: Nouveau rôle
            
        Returns:
            Tuple[bool, str]: (succès, message)
        """
        try:
            if new_role not in get_all_roles():
                return False, f"Rôle invalide. Choisissez parmi : {', '.join(get_all_roles())}"
            
            users_df = pd.read_csv(self.users_db_path)
            user_idx = users_df[users_df['username'] == username].index
            
            if user_idx.empty:
                return False, "Utilisateur introuvable."
            
            users_df.loc[user_idx[0], 'role'] = new_role
            users_df.to_csv(self.users_db_path, index=False, encoding='utf-8-sig')
            
            return True, f"Rôle de '{username}' mis à jour vers '{new_role}'."
            
        except Exception as e:
            return False, f"Erreur lors de la mise à jour du rôle: {e}"

def init_session_state():
    """Initialise les variables de session Streamlit"""
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'username' not in st.session_state:
        st.session_state.username = ""
    if 'email' not in st.session_state:
        st.session_state.email = ""
    if 'role' not in st.session_state:
        st.session_state.role = ""

def logout():
    """Déconnecte l'utilisateur"""
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.session_state.email = ""
    st.session_state.role = ""
    st.rerun()

def require_authentication(func):
    """Décorateur pour protéger les pages nécessitant une authentification"""
    def wrapper(*args, **kwargs):
        if not st.session_state.get('logged_in', False):
            st.warning("Vous devez être connecté pour accéder à cette page.")
            st.stop()
        return func(*args, **kwargs)
    return wrapper
