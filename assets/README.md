# 🎨 Assets - Logo FAO

## 📁 Contenu

Ce dossier contient les ressources visuelles de l'application.

### Logo FAO

**Fichier :** `fao_logo.png`
- **Dimensions :** 300x300 px
- **Format :** PNG
- **Couleurs :** 
  - Cercle principal : #0077B6 (Bleu FAO)
  - Bordure : #00B4D8 (Bleu clair)
  - Accent : #90E0EF (Bleu très clair)

## 🔄 Remplacer le Logo

Pour utiliser le logo officiel FAO :

### Option 1 : Remplacer le fichier PNG
1. Téléchargez le logo officiel FAO depuis : https://www.fao.org/
2. Renommez-le en `fao_logo.png`
3. Remplacez le fichier dans ce dossier
4. Redémarrez l'application

### Option 2 : Ajouter un logo SVG
1. Placez votre logo SVG ici et nommez-le `fao_logo.svg`
2. Le système utilisera automatiquement le PNG d'abord, puis le SVG

### Option 3 : Utiliser une URL
Modifiez le fichier `config.py` :

```python
FAO_LOGO_URL = "https://votre-url-logo.com/logo.png"
```

## 📝 Formats Supportés

- ✅ PNG (recommandé)
- ✅ SVG
- ✅ JPG
- ✅ URL externe

## 🎯 Recommandations

- **Taille recommandée :** 300x300 px minimum
- **Format :** PNG avec fond transparent
- **Poids :** < 500 KB pour une performance optimale

## 🔍 Priorité de Chargement

Le système charge le logo dans cet ordre :
1. `assets/fao_logo.png` (local PNG)
2. `assets/fao_logo.svg` (local SVG)
3. URL WikiMedia Commons (fallback)

---

**Note :** Le logo actuel est un placeholder généré automatiquement. Remplacez-le par le logo officiel FAO pour l'utilisation en production.
