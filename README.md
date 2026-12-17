# 🔐 Token Inspector - OAuth2 Introspection Server

Serveur OAuth2 léger pour valider les tokens JWT.

## 🚀 Démarrage rapide

```bash
# 1. Configuration
export SECRET_KEY="votre-cle-secrete"
export JWT_ALGORITHM="HS256"
export JWT_EXPIRATION_MINUTES="60"

# 2. Lancer le serveur
python oauth2_server.py

# → Port 8000, prêt à accepter les introspections
```

## 📌 Endpoints

```bash
# Générer un token
curl -X POST http://localhost:8000/oauth/token \
  -d "grant_type=password&username=alice@example.com&password=secret"

# Vérifier un token (introspection)
curl -X POST http://localhost:8000/oauth/introspect \
  -d "token=eyJhbG..."

# Health check
curl http://localhost:8000/health
```

## 🔗 Configuration du Backend

Ajouter à `.env`:

```bash
TOKEN_INTROSPECTION_URL=http://localhost:8000/oauth/introspect
SECRET_KEY="votre-cle-secrete"  # MÊME CLÉ que le serveur!
```

## 🚂 Déploiement Railway

Dans les paramètres GitHub du dépôt, sous **Secrets and variables → Actions** :

- Ajouter le secret `RAILWAY_TOKEN` avec un token de projet Railway pour l'environnement cible.
- Ajouter la variable `RAILWAY_SERVICE` avec le nom ou l'identifiant du service Railway cible.

Configurer également `SECRET_KEY` dans les variables du service Railway. Le déploiement est lancé après un push sur `main`.

## 📂 Fichiers

```
oauth2_server.py        ← Serveur principal
config.py               ← Configuration
token_validator.py      ← Valide les tokens (signature JWT)
token_generator.py      ← Génère les tokens
token_manager.py        ← Orchestration
token_inspector.py      ← Inspection des tokens
exceptions.py           ← Exceptions personnalisées
__init__.py             ← Package
```

## 📚 Documentation

- **ARCHITECTURE.txt** - Schéma complet du système
- **OAUTH2_GUIDE.md** - Guide détaillé

## 🧪 Tests

```bash
# Depuis un autre terminal, tester l'authentification
python -c "
import httpx
import asyncio

async def test():
    async with httpx.AsyncClient() as client:
        # 1. Générer un token
        resp = await client.post('http://localhost:8000/oauth/token',
            data={'grant_type': 'password', 'username': 'test@example.com'})
        token = resp.json()['access_token']
        print(f'✅ Token généré: {token[:30]}...')
        
        # 2. Vérifier le token
        resp = await client.post('http://localhost:8000/oauth/introspect',
            data={'token': token})
        print(f'✅ Validité: {resp.json()[\"active\"]}')

asyncio.run(test())
"
```

---

**Besoin d'aide ?** Vérifiez que `SECRET_KEY` est configurée et que les dépendances sont installées.
