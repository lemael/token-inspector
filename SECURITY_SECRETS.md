# 🔐 Gestion des secrets - Guide de sécurité

## ❌ JAMAIS faire ça

```yaml
# ❌ MAUVAIS - Secrets en dur dans le code
environment:
  - SECRET_KEY=super-secret-key-123
  - DATABASE_PASSWORD=password123
  - API_TOKEN=token123
```

Pourquoi? 
- 🚨 Visible dans git history
- 🚨 Stocké dans Docker layers
- 🚨 Visible dans les logs
- 🚨 Risque de fuite GitHub

## ✅ Méthode 1: Fichier `.env` (Local development)

### Créer `.env.local`
```bash
cp .env.example .env.local
```

### Remplir `.env.local`
```bash
# .env.local
SECRET_KEY=your-actual-secret-key-here-very-long
JWT_ALGORITHM=HS256
JWT_EXPIRATION_MINUTES=60
DEBUG=false
```

### Utiliser dans docker-compose
```yaml
env_file:
  - .env.local
```

### Lancer
```bash
docker-compose up
```

## ✅ Méthode 2: Secrets Docker (Production)

### Créer un secret
```bash
echo "your-secret-key" | docker secret create SECRET_KEY -
```

### Utiliser dans docker-compose
```yaml
services:
  token-inspector:
    secrets:
      - SECRET_KEY
    environment:
      - SECRET_KEY_FILE=/run/secrets/SECRET_KEY
```

### Lire le secret en Python
```python
import os

# Lire depuis file (secrets Docker)
secret_key = None
secret_file = os.getenv("SECRET_KEY_FILE")
if secret_file:
    with open(secret_file) as f:
        secret_key = f.read().strip()
else:
    # Fallback pour development
    secret_key = os.getenv("SECRET_KEY")
```

## ✅ Méthode 3: Variables d'environnement système

### Linux/Mac
```bash
export SECRET_KEY="your-secret-key"
docker-compose up
```

### Windows PowerShell
```powershell
$env:SECRET_KEY="your-secret-key"
docker-compose up
```

## ✅ Méthode 4: Railway (Production)

Railway gère les secrets automatiquement:

1. Allez dans: `Variables` → `Add Variable`
2. Ajoutez vos secrets directement dans le dashboard
3. Railway les injecte automatiquement

```
SECRET_KEY = your-actual-secret-key
JWT_ALGORITHM = HS256
JWT_EXPIRATION_MINUTES = 60
```

## 🛡️ Checklist de sécurité

### Git & VCS
- ✅ `.env` dans `.gitignore`
- ✅ `.env.local` dans `.gitignore`
- ✅ Utiliser `.env.example` (sans vraies valeurs)
- ✅ Ne jamais committer de secrets

### Docker
- ✅ Utiliser `env_file: .env.local`
- ✅ Ou utiliser Docker secrets (prod)
- ✅ Nettoyer les secrets du history

### Production
- ✅ Utiliser Railway variables d'environnement
- ✅ Ou variables système du serveur
- ✅ Ou gestionnaire de secrets (Vault, etc)
- ✅ Rotater les secrets régulièrement

## 📋 Structure des fichiers

```
inspector/
├── .env.example          ← Template (committer)
├── .env.local            ← Vos secrets (NE PAS committer)
├── .gitignore            ← Ignorer .env*
├── docker-compose.yml    ← Charge .env.local
└── Dockerfile
```

## 🔄 Workflow complet

### Local development
```bash
# 1. Copier le template
cp .env.example .env.local

# 2. Remplir avec vos vraies valeurs
nano .env.local

# 3. Lancer (charge automatiquement .env.local)
docker-compose up
```

### Production (Railway)
```bash
# 1. Ne pas utiliser .env
# 2. Ajouter les variables via Railway dashboard
# 3. Railway les injecte automatiquement
```

### Production (serveur)
```bash
# 1. Exporter les variables
export SECRET_KEY="production-secret-key"
export JWT_ALGORITHM="HS256"

# 2. Lancer le conteneur
docker run \
  -e SECRET_KEY=$SECRET_KEY \
  -e JWT_ALGORITHM=$JWT_ALGORITHM \
  token-inspector:latest
```

## ⚠️ Outils de scanning

Toujours scanner pour les secrets en dur:

```bash
# Avec git-secrets
git secrets --scan

# Avec truffleHog
pip install truffleHog
trufflehog filesystem .

# Avant commit
pre-commit install
```

## 🎯 Résumé

| Environnement | Méthode | Fichier |
|---------------|---------|---------|
| **Local** | `.env.local` | ✅ `.env.local` (non committer) |
| **Development** | `.env` | ✅ `.env.example` (committer) |
| **Docker** | Secrets | ✅ Docker secrets API |
| **Railway** | Dashboard | ✅ Interface web Railway |
| **Serveur** | Env vars | ✅ Variables système |

**Règle d'or:** Jamais de secrets en dur dans le code ou git! 🔐
