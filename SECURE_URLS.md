# URLs Sécurisées avec Tokens - Documentation

Système avancé pour sécuriser les communications entre serveurs en validant les **tokens JWT + les URLs** ensemble.

## 🎯 Cas d'usage

```
Server A → génère token + URL signée → Server B
                     ↓
            Server B valide les deux
                     ↓
         Requête autorisée et intègre
```

**Applications:**
- Microservices avec authentification mutuelle
- APIs protégées entre serveurs
- Webhooks sécurisés
- Requêtes inter-services

## 📦 Nouveaux modules

### `url_inspector.py`
Valide et signe les URLs avec HMAC-SHA256.

```python
from url_inspector import URLInspector
from config import TokenConfig

config = TokenConfig(secret_key="secret")
inspector = URLInspector(config)

# Signer une URL
url = "https://api.example.com/data?id=123"
token = "eyJhbG..."
signed_url = inspector.sign_url(url, token)

# Valider une URL
is_valid, clean_url, error = inspector.validate_url(signed_url, token)
```

### `secure_url_manager.py`
Orchestrateur principal pour gérer tokens + URLs.

```python
from secure_url_manager import SecureURLManager
from config import TokenConfig

config = TokenConfig(secret_key="secret-shared")
manager = SecureURLManager(config)

# Générer une requête sécurisée
user_data = {"user_id": 42, "action": "transfer"}
url = "https://server-b.com/api/transfer?amount=100"
token, signed_url = manager.generate_secure_request(user_data, url)

# Valider une requête sécurisée
is_valid, payload, clean_url, error = manager.validate_secure_request(
    token, signed_url
)
```

## 🔄 Flux de communication

### 1️⃣ Server A génère la requête

```python
manager = SecureURLManager.from_env()

# Données de l'utilisateur
user_data = {
    "user_id": 42,
    "action": "process_data",
    "timestamp": "2024-12-17T10:00:00Z"
}

# URL cible
target_url = "https://server-b.com/api/process?id=123"

# Générer token + URL signée
token, signed_url = manager.generate_secure_request(user_data, target_url)

# Envoyer à Server B
send_to_server_b(token=token, url=signed_url)
```

### 2️⃣ Server B reçoit et valide

```python
manager = SecureURLManager.from_env()  # Même clé secrète

# Recevoir de Server A
token = request.headers.get("Authorization")
url = request.args.get("redirect_url")

# Valider les deux
is_valid, payload, clean_url, error = manager.validate_secure_request(token, url)

if is_valid:
    # payload contient les données utilisateur
    # clean_url contient l'URL sans signature
    # Traiter la requête
    process_request(payload, clean_url)
else:
    # Rejeter la requête
    return error, 401
```

## 🔐 Sécurité

### Signature HMAC-SHA256

Chaque URL est signée avec:
- La clé secrète partagée
- Le token JWT
- Le hash SHA256

```
signature = HMAC-SHA256(
    key=secret_key,
    message="url:token"
)
```

### Validation timing-safe

Les signatures sont comparées avec `hmac.compare_digest()` pour éviter les timing attacks.

### Paramètres signés

- ✅ Les données dans l'URL sont protégées
- ✅ Les tokens ne peuvent pas être réutilisés avec une URL différente
- ✅ Les modifications d'URL sont détectées

## 📝 Exemple complet

```python
from secure_url_manager import SecureURLManager
from config import TokenConfig

# === SERVER A ===
config_a = TokenConfig(
    secret_key="shared-secret-key-123",
    expiration_minutes=5
)
manager_a = SecureURLManager(config_a)

# Générer la requête
user_data = {
    "user_id": 100,
    "email": "user@example.com",
    "action": "transfer_funds",
    "amount": 500
}
api_url = "https://payment-service.com/process?currency=EUR&recipient=alice@bank.com"

token, signed_url = manager_a.generate_secure_request(user_data, api_url)
print(f"Envoi - Token: {token}")
print(f"Envoi - URL: {signed_url}")

# === SERVER B ===
config_b = TokenConfig(
    secret_key="shared-secret-key-123",  # MÊME CLE
    expiration_minutes=5
)
manager_b = SecureURLManager(config_b)

# Valider la requête reçue
is_valid, payload, clean_url, error = manager_b.validate_secure_request(
    token, signed_url
)

if is_valid:
    print(f"✅ Valide!")
    print(f"User: {payload['user_id']}")
    print(f"Action: {payload['action']}")
    print(f"URL nettoyée: {clean_url}")
else:
    print(f"❌ Invalide: {error}")
```

## 🚀 Lancer les exemples

```bash
python example_secure_urls.py
```

Affiche 3 scénarios:
1. ✅ Requête valide entre serveurs
2. ❌ Tentatives de manipulation
3. 🔗 Réseau de serveurs sécurisés

## 📊 Comparaison

| Aspect | Token seul | URL seule | Token + URL |
|--------|-----------|----------|-----------|
| Authentification | ✅ | ❌ | ✅ |
| Intégrité URL | ❌ | ❌ | ✅ |
| Autorisation | ✅ | ❌ | ✅ |
| Données utilisateur | ✅ | ❌ | ✅ |
| Protection contre tampering | ⚠️ | ❌ | ✅ |

## 🔑 Architecture

```
SecureURLManager
├── TokenManager
│   ├── TokenGenerator
│   └── TokenValidator
├── URLInspector
│   ├── sign_url()
│   └── validate_url()
└── Orchestration
    └── validate_secure_request()
```

## 📌 Bonnes pratiques

✅ Partager la `SECRET_KEY` via des variables d'environnement sécurisées  
✅ Utiliser HTTPS pour toutes les transmissions  
✅ Définir une expiration appropriée pour les tokens  
✅ Logger les validations échouées  
✅ Monitorer les tentatives de tampering  
✅ Renouveler les secrets régulièrement  

## 🔗 Variables d'environnement

```bash
# Clé secrète partagée entre tous les serveurs
export SECRET_KEY="votre-cle-secrete-tres-longue-123456789"

# Configuration JWT
export JWT_ALGORITHM="HS256"
export JWT_EXPIRATION_MINUTES="5"
```

Voilà! Un système complet et sécurisé pour les communications inter-serveurs! 🔐
