# 📖 Guide d'Utilisation - FAO Project Tracker

## 🎯 Vue d'Ensemble

Le **FAO Project Tracker** est une application web sécurisée pour le suivi et la gestion des projets FAO en Guinée. Elle offre une authentification robuste, une gestion des rôles et des visualisations interactives.

---

## 👥 Rôles et Permissions

### 1️⃣ ADMIN (Administrateur)
**Accès complet à l'application**

✅ **Permissions :**
- Voir le dashboard complet
- Gérer les données (import, édition, suppression)
- Gérer les utilisateurs (création, activation, modification de rôles)
- Exporter toutes les données (CSV, PNG, PDF)
- Modifier les paramètres globaux
- Accéder aux logs système

📧 **Compte de démonstration :**
- Username: `admin`
- Password: `AdminFAO2024!`

---

### 2️⃣ DATA MANAGER (Gestionnaire de Données)
**Responsable de la gestion des données**

✅ **Permissions :**
- Voir le dashboard complet
- Importer des données CSV
- Éditer et supprimer des projets
- Exporter données complètes et filtrées (CSV)
- Exporter graphiques (PNG, PDF)
- Gérer les opérations en masse

❌ **Restrictions :**
- Ne peut pas gérer les utilisateurs
- Ne peut pas modifier les paramètres système

📧 **Compte de démonstration :**
- Username: `ibrahima.youla@fao.org`
- Password: `DataManager2024!`

---

### 3️⃣ CHEF DE PROJET
**Accès lecture seule avec exports limités**

✅ **Permissions :**
- Consulter le dashboard
- Utiliser les filtres
- Voir la carte interactive
- Voir les graphiques et statistiques
- Exporter données filtrées (CSV)
- Exporter graphiques (PNG)

❌ **Restrictions :**
- Lecture seule (pas d'édition)
- Pas d'accès à la gestion des données
- Pas d'export PDF

📧 **Compte de démonstration :**
- Username: `chef_projet`
- Password: `ChefProjet2024!`

---

### 4️⃣ PARTENAIRE
**Accès lecture seule minimal**

✅ **Permissions :**
- Consulter le dashboard
- Voir la carte interactive
- Voir les graphiques
- Exporter graphiques uniquement (PNG)

❌ **Restrictions :**
- Aucune édition
- Pas d'export CSV
- Pas d'export PDF
- Accès limité aux données détaillées

📧 **Compte de démonstration :**
- Username: `partenaire`
- Password: `Partenaire2024!`

---

## 🚀 Démarrage Rapide

### Installation

1. **Ouvrir PowerShell dans le dossier du projet**
   ```powershell
   cd C:\Users\LENOVO X1\Workspace\fao_project_tracker
   ```

2. **Exécuter le script de démarrage**
   ```powershell
   .\start.ps1
   ```

   Le script va automatiquement :
   - Créer l'environnement virtuel
   - Installer les dépendances
   - Démarrer l'application

3. **L'application s'ouvre automatiquement**
   - URL : `http://localhost:8501`
   - Si le navigateur ne s'ouvre pas, copiez l'URL manuellement

---

## 📊 Fonctionnalités Principales

### 1. Dashboard Interactif

**KPIs :**
- 📊 Nombre total de projets
- 💰 Budget alloué total
- 👥 Nombre de bénéficiaires

**Carte Interactive :**
- Visualisation géographique des projets
- Marqueurs colorés par secteur
- Popup détaillé pour chaque projet
- Zoom et navigation

**Graphiques d'Analyse :**
- Budget par secteur (graphique en barres)
- Tendance du budget cumulatif (courbe temporelle)
- Distribution par type de projet (camembert)
- Statut des projets (barres)

**Filtres :**
- Par secteur (Crops, Fisheries, Forestry, Livestock)
- Par type (Development, Technical Assistance, Emergency)
- Par statut (Ongoing, Completed, Planned)

---

### 2. Gestion des Données (Admin + Data Manager)

**Import de Données :**
- Télécharger un fichier CSV
- Validation automatique des colonnes
- Aperçu avant import
- Confirmation requise

**Colonnes Requises :**
```
project_id, title, sector_name, type_name, status, 
budget, beneficiaries, start_date, latitude, longitude, description
```

**Édition des Données :**
- Tableau interactif avec édition en direct
- Ajout de nouvelles lignes
- Suppression de lignes
- Validation des types de données
- Sauvegarde manuelle

**Statistiques :**
- Nombre total de projets
- Budget et bénéficiaires totaux
- Distribution par secteur et statut

**Opérations en Masse :**
- Suppression multiple par critères
- Export de la base complète

---

### 3. Gestion des Utilisateurs (Admin uniquement)

**Statistiques :**
- Total des utilisateurs
- Comptes actifs/inactifs
- Répartition par rôle
- Connexions récentes

**Créer un Utilisateur :**
1. Remplir le formulaire (username, email, rôle, mot de passe)
2. Le compte est créé mais inactif par défaut
3. L'administrateur doit l'activer

**Gérer un Utilisateur :**
- Modifier le rôle
- Activer/Désactiver le compte
- Voir les informations détaillées

---

### 4. Mon Compte

**Informations :**
- Nom d'utilisateur
- Email
- Rôle actuel
- Permissions détaillées

**Changement de Mot de Passe :**
1. Entrer l'ancien mot de passe
2. Entrer le nouveau mot de passe (min. 8 caractères)
3. Confirmer le nouveau mot de passe

---

## 📥 Exportation des Données

### Export CSV

| Rôle | Permission |
|------|-----------|
| Admin | ✅ Export complet et filtré |
| Data Manager | ✅ Export complet et filtré |
| Chef de Projet | ✅ Export filtré uniquement |
| Partenaire | ❌ Pas d'export CSV |

**Utilisation :**
1. Appliquer les filtres souhaités
2. Cliquer sur "Télécharger CSV"
3. Le fichier contient les données filtrées

### Export PNG (Graphiques)

| Rôle | Permission |
|------|-----------|
| Admin | ✅ |
| Data Manager | ✅ |
| Chef de Projet | ✅ |
| Partenaire | ✅ |

**Utilisation :**
- Fonctionnalité disponible prochainement
- Permettra d'exporter les graphiques en images

### Export PDF (Rapport Complet)

| Rôle | Permission |
|------|-----------|
| Admin | ✅ |
| Data Manager | ✅ |
| Chef de Projet | ❌ |
| Partenaire | ❌ |

**Utilisation :**
- Fonctionnalité disponible prochainement
- Générera un rapport PDF complet

---

## 🔒 Sécurité

### Authentification
- ✅ Hash bcrypt pour les mots de passe
- ✅ Sessions sécurisées
- ✅ Protection CSRF activée
- ✅ Comptes nécessitant activation

### Protection des Pages
- ✅ Vérification des permissions par rôle
- ✅ Redirection automatique si non autorisé
- ✅ Sessions expirables

### Bonnes Pratiques
- 🔐 Changez votre mot de passe régulièrement
- 🔐 Utilisez des mots de passe complexes (min. 8 caractères)
- 🔐 Ne partagez jamais vos identifiants
- 🔐 Déconnectez-vous après utilisation

---

## 🎨 Interface Utilisateur

### Couleurs FAO
- **Primaire :** Bleu (#0077B6)
- **Secondaire :** Bleu clair (#00B4D8)
- **Succès :** Vert/Bleu clair (#90E0EF)

### Secteurs (Codes Couleur)
- 🟢 **Crops (Cultures)** : Vert
- 🔵 **Fisheries (Pêche)** : Bleu
- 🟤 **Forestry (Forêt)** : Vert foncé
- 🟠 **Livestock (Élevage)** : Orange

---

## ❓ FAQ

### Comment réinitialiser mon mot de passe ?
Contactez l'administrateur (admin) ou le gestionnaire de données (ibrahima.youla@fao.org).

### Je ne vois pas certaines fonctionnalités
Vérifiez votre rôle et les permissions associées. Certaines fonctionnalités sont réservées aux administrateurs.

### Comment importer des données ?
1. Préparez un fichier CSV avec les colonnes requises
2. Allez dans "Gestion des Données"
3. Téléchargez le fichier
4. Vérifiez l'aperçu
5. Confirmez l'import

### Les données sont-elles sauvegardées automatiquement ?
Non, vous devez cliquer sur "Sauvegarder" après chaque modification dans l'éditeur de données.

### Puis-je supprimer des projets ?
Oui, si vous êtes Admin ou Data Manager. Utilisez l'éditeur de données ou les opérations en masse.

---

## 📞 Support

**Gestionnaire de Données :**
- 📧 Email : ibrahima.youla@fao.org
- 💬 Pour toute question sur les données ou problèmes techniques

**Administrateur :**
- 📧 Email : admin@fao.org
- 💬 Pour les questions d'accès et de gestion des utilisateurs

---

## 🔄 Mises à Jour

**Version Actuelle :** 1.0.0  
**Dernière Mise à Jour :** Décembre 2024

**Fonctionnalités À Venir :**
- ✨ Export graphiques PNG
- ✨ Génération de rapports PDF
- ✨ Notifications par email
- ✨ Historique des modifications
- ✨ Recherche avancée
- ✨ Filtres personnalisés sauvegardés
- ✨ Mode sombre

---

**Copyright © 2024 FAO - Ibrahima Youla. Tous droits réservés.**
