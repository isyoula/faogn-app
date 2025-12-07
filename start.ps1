# Script de démarrage pour l'application FAO Project Tracker
# PowerShell Script

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  FAO Project Tracker - Démarrage" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Vérifier si Python est installé
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Python détecté: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python n'est pas installé ou n'est pas dans le PATH" -ForegroundColor Red
    Write-Host "  Veuillez installer Python depuis https://www.python.org/" -ForegroundColor Yellow
    pause
    exit 1
}

# Vérifier si l'environnement virtuel existe
if (Test-Path ".venv") {
    Write-Host "✓ Environnement virtuel détecté" -ForegroundColor Green
} else {
    Write-Host "✗ Environnement virtuel non trouvé" -ForegroundColor Yellow
    Write-Host "  Création de l'environnement virtuel..." -ForegroundColor Cyan
    python -m venv .venv
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ Environnement virtuel créé" -ForegroundColor Green
    } else {
        Write-Host "✗ Erreur lors de la création de l'environnement virtuel" -ForegroundColor Red
        pause
        exit 1
    }
}

# Activer l'environnement virtuel
Write-Host ""
Write-Host "Activation de l'environnement virtuel..." -ForegroundColor Cyan
& ".venv\Scripts\Activate.ps1"

# Installer/Mettre à jour les dépendances
Write-Host ""
Write-Host "Vérification des dépendances..." -ForegroundColor Cyan
python -m pip install --upgrade pip --quiet
pip install -r requirements.txt --quiet

if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Dépendances installées" -ForegroundColor Green
} else {
    Write-Host "✗ Erreur lors de l'installation des dépendances" -ForegroundColor Red
    pause
    exit 1
}

# Démarrer l'application Streamlit
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Démarrage de l'application..." -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "L'application va s'ouvrir dans votre navigateur." -ForegroundColor Yellow
Write-Host "Pour arrêter l'application, appuyez sur Ctrl+C" -ForegroundColor Yellow
Write-Host ""

streamlit run app.py
