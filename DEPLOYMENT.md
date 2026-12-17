# 🚀 Guide de déploiement sur Railway

## Fichiers nécessaires (créés ✅)

| Fichier | Rôle | Obligatoire |
|---------|------|-----------|
| `requirements.txt` | Liste des dépendances Python | ✅ OUI |
| `runtime.txt` | Version Python à utiliser | ⚠️ Recommandé |
| `Procfile` | Comment lancer l'application | ⚠️ Recommandé |
| `.gitignore` | Fichiers à ignorer dans git | ⚠️ Recommandé |
| `README.md` | Documentation du projet | 📌 Bon à avoir |

## Étape 1: Préparation locale

```bash
# 1. Initialiser git (si pas déjà fait)
cd /home/mael/Dokumente/idee/inspector
git init

# 2. Vérifier que tout fonctionne
pip install -r requirements.txt
python test_tokens.py

# 3. Committer les fichiers
git add .
git commit -m "Initial commit: token management system"
```

## Étape 2: Déployer sur Railway

### Option A: Via GitHub (recommandé)

```bash
# 1. Pousser vers GitHub
git remote add origin https://github.com/YOUR_USERNAME/token-inspector.git
git branch -M main
git push -u origin main

# 2. Se connecter à Railway
# - Aller sur https://railway.app
# - Cliquer "New Project"
# - "Deploy from GitHub"
# - Sélectionner votre repo
# - Laisser Railway configurer automatiquement
```

### Option B: CLI Railway

```bash
# 1. Installer Railway CLI
npm install -g @railway/cli

# 2. Se connecter
railway login

# 3. Créer et déployer
railway init
railway up
```

## ⚙️ Configuration Railway

Railway détectera automatiquement:
- ✅ Python (via `runtime.txt`)
- ✅ Dépendances (via `requirements.txt`)
- ✅ Commande de lancement (via `Procfile`)

### Variables d'environnement à ajouter

Dans le dashboard Railway:

```
SECRET_KEY=votre-cle-secrete-tres-securisee
JWT_ALGORITHM=HS256
JWT_EXPIRATION_MINUTES=60
```

## 📊 Vérifier le déploiement

```bash
# Voir les logs
railway logs

# Checker le statut
railway status
```

## 💡 Tips importants

✅ **Ne pas committer** les `.env` locaux (protégés par `.gitignore`)  
✅ **Utiliser les variables d'environnement** de Railway  
✅ **Tester localement avant** de pousser  
✅ **Vérifier les logs** si erreur au déploiement  

## 🔗 Liens utiles

- [Railway Docs](https://docs.railway.app)
- [Python on Railway](https://docs.railway.app/deploy/deployments/railroad)
- [Environment Variables](https://docs.railway.app/develop/variables)
