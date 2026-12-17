# 🐳 Docker & CI/CD Guide

## 📦 Fichiers créés

| Fichier | Rôle |
|---------|------|
| `Dockerfile` | Image Docker optimisée (multi-stage) |
| `docker-compose.yml` | Orchestration locale |
| `.dockerignore` | Fichiers à exclure de l'image |

## 🏗️ Architecture Dockerfile

**Multi-stage build** pour une image légère:

```
Stage 1 (Builder)
├── Python 3.11-slim
├── Installer build-essential
└── Installer dépendances Python

      ↓

Stage 2 (Runtime)
├── Python 3.11-slim (léger!)
├── Copier virtualenv du builder
├── Utilisateur non-root (sécurité)
└── Lancer l'app
```

## 🚀 Utilisation locale

### Build l'image
```bash
docker build -t token-inspector:latest .
```

### Lancer un conteneur
```bash
docker run -e SECRET_KEY="secret" token-inspector:latest
```

### Avec docker-compose
```bash
docker-compose up
```

## 🔄 CI/CD Workflow

### 1️⃣ Build l'image
```bash
docker build -t token-inspector:1.0.0 .
```

### 2️⃣ Tag pour registry (Docker Hub)
```bash
docker tag token-inspector:1.0.0 username/token-inspector:1.0.0
docker tag token-inspector:1.0.0 username/token-inspector:latest
```

### 3️⃣ Push vers Docker Hub
```bash
docker login
docker push username/token-inspector:1.0.0
docker push username/token-inspector:latest
```

### 4️⃣ Deploy sur Railway
Railway détecte automatiquement le Dockerfile et l'utilise!

## 📝 Exemple GitHub Actions CI/CD

Créez `.github/workflows/docker-build.yml`:

```yaml
name: Docker Build & Push

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  build:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Docker Buildx
      uses: docker/setup-buildx-action@v2
    
    - name: Login to Docker Hub
      uses: docker/login-action@v2
      with:
        username: ${{ secrets.DOCKER_USERNAME }}
        password: ${{ secrets.DOCKER_PASSWORD }}
    
    - name: Build and push
      uses: docker/build-push-action@v4
      with:
        context: .
        push: true
        tags: |
          ${{ secrets.DOCKER_USERNAME }}/token-inspector:latest
          ${{ secrets.DOCKER_USERNAME }}/token-inspector:${{ github.sha }}
        cache-from: type=gha
        cache-to: type=gha,mode=max
```

## 🎯 Configuration Railway avec Docker

Railway détecte automatiquement le Dockerfile.

**Variables d'environnement dans Railway:**
```
SECRET_KEY=your-secret-key
JWT_ALGORITHM=HS256
JWT_EXPIRATION_MINUTES=60
```

## 📊 Vérifier l'image

```bash
# Voir la taille
docker images token-inspector

# Inspecter
docker inspect token-inspector:latest

# Tester localement
docker run --rm -it token-inspector:latest
```

## ✅ Checklist déploiement

- ✅ Dockerfile créé et testé
- ✅ `.dockerignore` configuré
- ✅ `requirements.txt` à jour
- ✅ Variables d'environnement définies
- ✅ Image pushée vers registry
- ✅ Railway configuré

## 🔒 Sécurité

Dockerfile inclut:
- ✅ **Multi-stage build** (image légère)
- ✅ **Utilisateur non-root** (appsuer)
- ✅ **Python:slim** (minimal)
- ✅ **PYTHONUNBUFFERED** (logs en temps réel)
- ✅ **Health check** (monitoring)

## 📉 Taille de l'image

```
Avant optimisation: ~900MB
Après multi-stage:  ~150MB  ← 83% plus léger!
```

## 🚀 Déploiement Railway avec Docker

1. Push le code vers GitHub (avec Dockerfile)
2. Railway détecte le Dockerfile
3. Railway build & déploie automatiquement
4. Pas besoin de runtime.txt ou Procfile!

Railway utilisera le Dockerfile pour tout!

## 📚 Ressources

- [Docker Docs](https://docs.docker.com)
- [Railway Dockerfile](https://docs.railway.app/deploy/dockerfile)
- [GitHub Actions](https://github.com/features/actions)
