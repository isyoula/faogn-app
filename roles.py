"""
Gestion des rôles et permissions pour l'application FAO
"""
from enum import Enum
from typing import Dict, List

class Role(Enum):
    """Énumération des rôles disponibles"""
    ADMIN = "Admin"
    DATA_MANAGER = "Data Manager"
    CHEF_PROJET = "Chef de Projet"
    PARTENAIRE = "Partenaire"

class Permission(Enum):
    """Énumération des permissions disponibles"""
    # Lecture
    VIEW_DASHBOARD = "view_dashboard"
    VIEW_MAP = "view_map"
    VIEW_CHARTS = "view_charts"
    VIEW_DATA = "view_data"
    
    # Gestion des données
    EDIT_DATA = "edit_data"
    DELETE_DATA = "delete_data"
    IMPORT_DATA = "import_data"
    
    # Export
    EXPORT_CSV_ALL = "export_csv_all"
    EXPORT_CSV_FILTERED = "export_csv_filtered"
    EXPORT_PNG = "export_png"
    EXPORT_PDF = "export_pdf"
    
    # Administration
    MANAGE_USERS = "manage_users"
    MODIFY_SETTINGS = "modify_settings"
    ACCESS_LOGS = "access_logs"

# === MAPPING RÔLES -> PERMISSIONS ===
ROLE_PERMISSIONS: Dict[Role, List[Permission]] = {
    Role.ADMIN: [
        # Accès complet
        Permission.VIEW_DASHBOARD,
        Permission.VIEW_MAP,
        Permission.VIEW_CHARTS,
        Permission.VIEW_DATA,
        Permission.EDIT_DATA,
        Permission.DELETE_DATA,
        Permission.IMPORT_DATA,
        Permission.EXPORT_CSV_ALL,
        Permission.EXPORT_CSV_FILTERED,
        Permission.EXPORT_PNG,
        Permission.EXPORT_PDF,
        Permission.MANAGE_USERS,
        Permission.MODIFY_SETTINGS,
        Permission.ACCESS_LOGS,
    ],
    
    Role.DATA_MANAGER: [
        # Accès complet aux données
        Permission.VIEW_DASHBOARD,
        Permission.VIEW_MAP,
        Permission.VIEW_CHARTS,
        Permission.VIEW_DATA,
        Permission.EDIT_DATA,
        Permission.DELETE_DATA,
        Permission.IMPORT_DATA,
        Permission.EXPORT_CSV_ALL,
        Permission.EXPORT_CSV_FILTERED,
        Permission.EXPORT_PNG,
        Permission.EXPORT_PDF,
    ],
    
    Role.CHEF_PROJET: [
        # Lecture seule + export filtré
        Permission.VIEW_DASHBOARD,
        Permission.VIEW_MAP,
        Permission.VIEW_CHARTS,
        Permission.VIEW_DATA,
        Permission.EXPORT_CSV_FILTERED,
        Permission.EXPORT_PNG,
    ],
    
    Role.PARTENAIRE: [
        # Lecture seule + export graphiques uniquement
        Permission.VIEW_DASHBOARD,
        Permission.VIEW_MAP,
        Permission.VIEW_CHARTS,
        Permission.VIEW_DATA,
        Permission.EXPORT_PNG,
    ],
}

def has_permission(role_str: str, permission: Permission) -> bool:
    """
    Vérifie si un rôle a une permission spécifique
    
    Args:
        role_str: Le nom du rôle (string)
        permission: La permission à vérifier
        
    Returns:
        bool: True si le rôle a la permission, False sinon
    """
    try:
        # Convertir le string en enum Role
        role = None
        for r in Role:
            if r.value == role_str:
                role = r
                break
        
        if role is None:
            return False
            
        return permission in ROLE_PERMISSIONS.get(role, [])
    except (KeyError, ValueError):
        return False

def get_role_permissions(role_str: str) -> List[str]:
    """
    Retourne la liste des permissions pour un rôle donné
    
    Args:
        role_str: Le nom du rôle (string)
        
    Returns:
        List[str]: Liste des noms de permissions
    """
    try:
        role = None
        for r in Role:
            if r.value == role_str:
                role = r
                break
        
        if role is None:
            return []
            
        permissions = ROLE_PERMISSIONS.get(role, [])
        return [p.value for p in permissions]
    except (KeyError, ValueError):
        return []

def get_role_description(role_str: str) -> str:
    """
    Retourne la description d'un rôle
    
    Args:
        role_str: Le nom du rôle (string)
        
    Returns:
        str: Description du rôle
    """
    descriptions = {
        Role.ADMIN.value: "Accès complet : gestion des utilisateurs, modification de toutes les données, exports illimités",
        Role.DATA_MANAGER.value: "Gestion complète des données : import, édition, suppression, exports complets",
        Role.CHEF_PROJET.value: "Lecture seule : consultation du dashboard, exports filtrés (CSV + graphiques)",
        Role.PARTENAIRE.value: "Lecture seule : consultation du dashboard, export graphiques uniquement",
    }
    return descriptions.get(role_str, "Rôle inconnu")

def can_edit_data(role_str: str) -> bool:
    """Vérifie si le rôle peut éditer les données"""
    return has_permission(role_str, Permission.EDIT_DATA)

def can_export_csv(role_str: str) -> bool:
    """Vérifie si le rôle peut exporter en CSV"""
    return (has_permission(role_str, Permission.EXPORT_CSV_ALL) or 
            has_permission(role_str, Permission.EXPORT_CSV_FILTERED))

def can_export_pdf(role_str: str) -> bool:
    """Vérifie si le rôle peut exporter en PDF"""
    return has_permission(role_str, Permission.EXPORT_PDF)

def can_manage_users(role_str: str) -> bool:
    """Vérifie si le rôle peut gérer les utilisateurs"""
    return has_permission(role_str, Permission.MANAGE_USERS)

def get_all_roles() -> List[str]:
    """Retourne la liste de tous les rôles disponibles"""
    return [role.value for role in Role]
