# 🚀 Guide de Déploiement - FAO Project Tracker

## 📋 Table des Matières
1. [Déploiement Local](#déploiement-local)
2. [Streamlit Cloud (Recommandé)](#streamlit-cloud)
3. [AWS EC2](#aws-ec2)
4. [Google Cloud Platform](#google-cloud-platform)
5. [Docker](#docker)

---

## 🏠 Déploiement Local

### Prérequis
- Python 3.8+
- pip ou uv

### Installation

1. **Cloner le projet**
   ```bash
   cd C:\Users\LENOVO X1\Workspace\fao_project_tracker
   ```

2. **Créer un environnement virtuel**
   ```bash
   python -m venv .venv
   ```

3. **Activer l'environnement**
   - Windows PowerShell:
     ```powershell
     .\.venv\Scripts\Activate.ps1
     ```
   - Windows CMD:
     ```cmd
     .venv\Scripts\activate.bat
     ```

4. **Installer les dépendances**
   ```bash
   pip install -r requirements.txt
   ```

5. **Démarrer l'application**
   ```bash
   streamlit run app.py
   ```
   
   Ou utiliser le script de démarrage :
   ```powershell
   .\start.ps1
   ```

L'application sera accessible à : `http://localhost:8501`

---

## ☁️ Streamlit Cloud (Recommandé)

### Avantages
- ✅ Gratuit pour les projets publics
- ✅ Déploiement en 1 clic
- ✅ SSL automatique
- ✅ Mise à jour automatique via Git

### Étapes

1. **Préparer le repository Git**
   ```bash
   git init
   git add .
   git commit -m "Initial commit: FAO Project Tracker"
   ```

2. **Pousser vers GitHub/GitLab**
   ```bash
   git remote add origin https://github.com/VOTRE_USERNAME/fao_project_tracker.git
   git push -u origin main
   ```

3. **Déployer sur Streamlit Cloud**
   - Aller sur https://streamlit.io/cloud
   - Se connecter avec GitHub
   - Cliquer sur "New app"
   - Sélectionner votre repository
   - Fichier principal : `app.py`
   - Cliquer sur "Deploy"

4. **Configuration des secrets** (si nécessaire)
   - Dans les paramètres de l'app sur Streamlit Cloud
   - Ajouter des secrets dans `.streamlit/secrets.toml`

### Limitations
- 1 Go de RAM
- 1 CPU
- Apps publiques par défaut (nécessite un compte payant pour apps privées)

---

## 🖥️ AWS EC2

### Configuration

1. **Lancer une instance EC2**
   - AMI : Ubuntu 22.04 LTS
   - Type : t2.small (minimum)
   - Ouvrir le port 8501 dans le Security Group

2. **Se connecter via SSH**
   ```bash
   ssh -i votre-cle.pem ubuntu@IP_INSTANCE
   ```

3. **Installer les dépendances**
   ```bash
   sudo apt update
   sudo apt install python3-pip python3-venv -y
   ```

4. **Cloner et configurer l'application**
   ```bash
   git clone https://github.com/VOTRE_USERNAME/fao_project_tracker.git
   cd fao_project_tracker
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

5. **Démarrer avec systemd**

   Créer `/etc/systemd/system/fao-tracker.service` :
   ```ini
   [Unit]
   Description=FAO Project Tracker
   After=network.target

   [Service]
   Type=simple
   User=ubuntu
   WorkingDirectory=/home/ubuntu/fao_project_tracker
   Environment="PATH=/home/ubuntu/fao_project_tracker/.venv/bin"
   ExecStart=/home/ubuntu/fao_project_tracker/.venv/bin/streamlit run app.py --server.port 8501 --server.address 0.0.0.0

   [Install]
   WantedBy=multi-user.target
   ```

   Activer le service :
   ```bash
   sudo systemctl daemon-reload
   sudo systemctl enable fao-tracker
   sudo systemctl start fao-tracker
   ```

6. **Configurer Nginx (optionnel)**
   ```bash
   sudo apt install nginx -y
   ```

   Créer `/etc/nginx/sites-available/fao-tracker` :
   ```nginx
   server {
       listen 80;
       server_name votre-domaine.com;

       location / {
           proxy_pass http://localhost:8501;
           proxy_http_version 1.1;
           proxy_set_header Upgrade $http_upgrade;
           proxy_set_header Connection "upgrade";
           proxy_set_header Host $host;
       }
   }
   ```

   Activer :
   ```bash
   sudo ln -s /etc/nginx/sites-available/fao-tracker /etc/nginx/sites-enabled/
   sudo nginx -t
   sudo systemctl restart nginx
   ```

---

## 🌐 Google Cloud Platform

### App Engine

1. **Créer `app.yaml`**
   ```yaml
   runtime: python39
   entrypoint: streamlit run app.py --server.port 8080 --server.address 0.0.0.0

   instance_class: F2

   automatic_scaling:
     min_instances: 1
     max_instances: 3
   ```

2. **Déployer**
   ```bash
   gcloud app deploy
   ```

### Compute Engine
Similaire à AWS EC2, suivre les mêmes étapes avec les commandes GCP.

---

## 🐳 Docker

### Créer `Dockerfile`

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Créer `docker-compose.yml`

```yaml
version: '3.8'

services:
  fao-tracker:
    build: .
    ports:
      - "8501:8501"
    volumes:
      - ./data:/app/data
      - ./exports:/app/exports
    environment:
      - STREAMLIT_SERVER_HEADLESS=true
      - STREAMLIT_SERVER_PORT=8501
    restart: unless-stopped
```

### Démarrer avec Docker

```bash
# Build
docker-compose build

# Démarrer
docker-compose up -d

# Voir les logs
docker-compose logs -f

# Arrêter
docker-compose down
```

---

## 🔒 Sécurité Production

### Recommandations

1. **Variables d'environnement**
   - Ne jamais committer de secrets
   - Utiliser `.streamlit/secrets.toml` pour Streamlit Cloud
   - Utiliser des variables d'environnement pour les autres plateformes

2. **HTTPS**
   - Utiliser un certificat SSL (Let's Encrypt gratuit)
   - Configurer Nginx avec SSL

3. **Firewall**
   - N'ouvrir que les ports nécessaires
   - Utiliser un Security Group / Firewall

4. **Sauvegarde**
   - Sauvegarder régulièrement les fichiers `data/users.csv` et `data/projects.csv`
   - Utiliser un système de stockage cloud (S3, GCS)

5. **Monitoring**
   - Mettre en place des alertes
   - Utiliser CloudWatch (AWS) ou Cloud Monitoring (GCP)

---

## 📊 Comparaison des Options

| Critère | Streamlit Cloud | AWS EC2 | GCP | Docker |
|---------|----------------|---------|-----|--------|
| **Coût** | Gratuit/Payant | ~$10-50/mois | ~$10-50/mois | Dépend de l'hébergement |
| **Simplicité** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Contrôle** | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Scalabilité** | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Maintenance** | Aucune | Moyenne | Moyenne | Faible |

---

## 🎯 Recommandation

Pour la FAO :
- **Phase de test/démo** : Streamlit Cloud (rapide et gratuit)
- **Production** : AWS EC2 ou GCP (plus de contrôle et sécurité)
- **Portabilité** : Docker (facile à déplacer entre environnements)

---

## 📞 Support

Pour toute question sur le déploiement :
- Email : ibrahima.youla@fao.org
- Issues : GitHub repository

---

**Dernière mise à jour :** Décembre 2024
