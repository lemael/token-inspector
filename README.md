# Token Inspector - Documentation

Système professionnel de gestion des JWT tokens avec architecture modulaire + **validation sécurisée des URLs**.

## 🆕 Nouveauté: URLs sécurisées

Validez tokens ET URLs ensemble pour les requêtes inter-serveurs!

```python
from secure_url_manager import SecureURLManager

manager = SecureURLManager.from_env()

# Server A: Générer
token, signed_url = manager.generate_secure_request(
    {"user_id": 42}, 
    "https://server-b.com/api/endpoint"
)

# Server B: Valider
is_valid, payload, url, error = manager.validate_secure_request(token, signed_url)
```

👉 Voir [SECURE_URLS.md](SECURE_URLS.md) pour la documentation complète.

## Structure du projet

```
inspector/
├── __init__.py                      # Exports publics du package
├── config.py                        # Configuration et constantes
├── exceptions.py                    # Exceptions personnalisées
├── token_generator.py               # Génération des tokens
├── token_validator.py               # Validation des tokens
├── url_inspector.py                 # Validation des URLs (NOUVEAU)
├── token_manager.py                 # Orchestration tokens
├── secure_url_manager.py            # Tokens + URLs (NOUVEAU)
├── example.py                       # Exemples tokens simples
├── example_secure_urls.py           # Exemples URLs sécurisées (NOUVEAU)
├── test_tokens.py                   # Test script
├── README.md                        # Cette doc
├── README_DE.md                     # Documentation allemande
├── SECURE_URLS.md                   # Doc URLs sécurisées (NOUVEAU)
├── DEPLOYMENT.md                    # Guide Railway
└── requirements.txt                 # Dépendances
```

## Modules

### `config.py`
Gestion centralisée de la configuration JWT.

```python
from config import TokenConfig

# Depuis l'environnement
config = TokenConfig.from_env()

# Ou manuellement
config = TokenConfig(
    secret_key="votre-clé-secrète",
    algorithm="HS256",
    expiration_minutes=60
)
```

### `exceptions.py`
Exceptions spécifiques pour une meilleure gestion d'erreurs.

```python
from exceptions import (
    TokenError,
    TokenExpiredError,
    TokenInvalidSignatureError,
    TokenInvalidError,
    TokenConfigError
)
```

### `token_generator.py`
Responsable de la création des tokens JWT.

```python
from token_generator import TokenGenerator
from config import TokenConfig

config = TokenConfig(secret_key="secret")
generator = TokenGenerator(config)
token = generator.generate({"user_id": 123})
```

### `token_validator.py`
Validation et extraction des payloads.

```python
from token_validator import TokenValidator

validator = TokenValidator(config)

# Validation complète
is_valid, payload, error = validator.validate(token)

# Extraction sans validation (debug)
success, payload, error = validator.extract_payload(token)
```

### `token_manager.py`
Point d'entrée principal orchestrant tous les services.

```python
from token_manager import TokenManager

# Configuration depuis l'environnement
manager = TokenManager.from_env()

# Ou avec configuration personnalisée
manager = TokenManager(config)

# Utilisation
token = manager.generate_token({"user_id": 123})
is_valid, payload, error = manager.validate_token(token)
success, new_token, error = manager.refresh_token(token)
payload_data = manager.extract_payload(token)
```

### `url_inspector.py` (NOUVEAU)
Validation et signature des URLs avec HMAC-SHA256.

```python
from url_inspector import URLInspector

inspector = URLInspector(config)

# Signer une URL
signed_url = inspector.sign_url(url, token)

# Valider une URL
is_valid, clean_url, error = inspector.validate_url(signed_url, token)
```

### `secure_url_manager.py` (NOUVEAU)
Orchestrateur pour tokens + URLs sécurisés.

```python
from secure_url_manager import SecureURLManager

manager = SecureURLManager.from_env()

# Générer une requête sécurisée
token, signed_url = manager.generate_secure_request(
    user_data={"user_id": 123},
    url="https://api.example.com/endpoint?id=42"
)

# Valider une requête sécurisée
is_valid, payload, clean_url, error = manager.validate_secure_request(
    token, signed_url
)
```

## Utilisation

### Installation des dépendances
```bash
pip install pyjwt
```

### Configuration via variables d'environnement
```bash
export SECRET_KEY="votre-clé-secrète"
export JWT_ALGORITHM="HS256"
export JWT_EXPIRATION_MINUTES="60"
```

### Exemple: Tokens simples
```python
from token_manager import TokenManager

# Créer le manager
manager = TokenManager.from_env()

# Générer un token
user_data = {"user_id": 42, "role": "admin"}
token = manager.generate_token(user_data)

# Valider un token
is_valid, payload, error = manager.validate_token(token)
if is_valid:
    print(f"Token valide: {payload}")
else:
    print(f"Erreur: {error}")

# Renouveler un token
success, new_token, error = manager.refresh_token(token)
```

### Exemple: URLs sécurisées (inter-serveurs)
```python
from secure_url_manager import SecureURLManager

# === SERVER A ===
manager_a = SecureURLManager.from_env()

# Générer une requête sécurisée
user_data = {"user_id": 42, "action": "transfer"}
target_url = "https://server-b.com/api/transfer?amount=100"
token, signed_url = manager_a.generate_secure_request(user_data, target_url)

# Envoyer à Server B
send_request(token=token, url=signed_url)

# === SERVER B ===
manager_b = SecureURLManager.from_env()  # Même clé secrète

# Valider la requête reçue
is_valid, payload, clean_url, error = manager_b.validate_secure_request(
    token, signed_url
)

if is_valid:
    print(f"Requête valide!")
    print(f"Utilisateur: {payload['user_id']}")
    print(f"URL nettoyée: {clean_url}")
    # Traiter la requête
else:
    print(f"Erreur: {error}")
```

## Avantages de cette architecture

✅ **Responsabilité unique** - Chaque classe a une seule responsabilité
✅ **Testabilité** - Facile de tester chaque module indépendamment
✅ **Maintenabilité** - Code organisé et facile à comprendre
✅ **Réutilisabilité** - Composants découplés et réutilisables
✅ **Extensibilité** - Facile d'ajouter de nouvelles fonctionnalités
✅ **Configuration flexible** - Support de l'environnement et configuration personnalisée

## Exécution des exemples

### Tokens simples
```bash
python test_tokens.py
```

### URLs sécurisées (NOUVEAU)
```bash
python example_secure_urls.py
```

Affiche 3 scénarios:
1. ✅ Requête valide entre serveurs
2. ❌ Tentatives de manipulation détectées
3. 🔗 Réseau de serveurs sécurisés
