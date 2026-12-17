#!/usr/bin/env python3
"""
GUIDE: Comment utiliser Token Inspector comme serveur OAuth2 d'introspection
"""

# ============ ARCHITECTURE ============

"""
AVANT (Serveur OAuth2 externe):

    Backend FastAPI              OAuth2 Server (externe)
       |                              |
       |-- POST /oauth/introspect -->|
       |   token=eyJhbG...           |
       |                              |
       |<-- {active: true, ...} ------|

    TOKEN_INTROSPECTION_URL = "https://your-auth-server.com/oauth/introspect"


MAINTENANT (Token Inspector comme serveur):

    Backend FastAPI              Token Inspector
       |                         (ce projet)
       |-- POST /oauth/introspect -->|
       |   token=eyJhbG...           |
       |                              | (utilise token_validator.py)
       |<-- {active: true, ...} ------|

    TOKEN_INTROSPECTION_URL = "http://localhost:8000/oauth/introspect"
"""


# ============ ÉTAPE 1: Démarrer Token Inspector comme serveur OAuth2 ============

"""
Terminal 1: Lancer le serveur d'introspection

    export SECRET_KEY="votre-cle-secrete"
    python oauth2_server.py

    Output:
    🚀 Token Inspector OAuth2 Introspection Server
    📌 Endpoints:
      POST /oauth/introspect        - Vérifier un token
      POST /oauth/token             - Générer un token
      GET  /health                  - Health check
      POST /debug/validate          - Debug

    📚 Documentation: http://localhost:8000/docs
"""


# ============ ÉTAPE 2: Configurer ton backend ============

"""
Modifier .env dans TON PROJET:

    # AVANT (serveur externe):
    TOKEN_INTROSPECTION_URL=https://your-auth-server.com/oauth/introspect
    INTROSPECTION_TOKEN=your-token

    # MAINTENANT (Token Inspector):
    TOKEN_INTROSPECTION_URL=http://localhost:8000/oauth/introspect
    INTROSPECTION_TOKEN=  # (optionnel, pas nécessaire)
    DEV_MODE=false
"""


# ============ ÉTAPE 3: Tester le flow complet ============

"""
Terminal 2: Test le flow OAuth2

1. Générer un token depuis Token Inspector:

   curl -X POST http://localhost:8000/oauth/token \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "grant_type=password&username=alice@example.com&password=secret"

   Response:
   {
       "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
       "token_type": "Bearer",
       "expires_in": 3600,
       "scope": "read write"
   }

2. Copier le token et vérifier son validité:

   curl -X POST http://localhost:8000/oauth/introspect \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "token=eyJhbGc..."

   Response:
   {
       "active": true,
       "scope": "read write",
       "username": "alice@example.com",
       "token_type": "Bearer",
       "exp": 1703089234,
       "sub": "12345"
   }

3. Maintenant ton backend reçoit ce token et l'envoie à Token Inspector:

   TON BACKEND:
   - Reçoit Authorization: Bearer eyJhbGc...
   - Appelle TOKEN_INTROSPECTION_URL = "http://localhost:8000/oauth/introspect"
   - Token Inspector répond {active: true, ...}
   - Backend permet l'accès ✅
"""


# ============ ÉTAPE 4: Flow complet avec ton backend ============

"""
Terminal 3: Tester ton backend FastAPI

1. Accéder à un endpoint protégé:

   TOKEN="eyJhbGc..."  # Token généré à l'étape 1

   curl -X GET http://localhost:5000/api/protected \
     -H "Authorization: Bearer $TOKEN"

   TON BACKEND FAIT:
   1. Reçoit le token du header
   2. Appelle Token Inspector: POST /oauth/introspect
   3. Token Inspector utilise token_validator.py pour vérifier
   4. Répond {active: true}
   5. Ton backend permet l'accès

   Response: ✅ Données protégées
"""


# ============ RÉSUMÉ ============

"""
✅ AVANTAGES:

1. Pas de serveur OAuth2 externe nécessaire
2. Tokens vérifiés localement (rapide)
3. Zéro dépendance à un serveur externe
4. Peut être déployé avec ton app
5. JWT + OAuth2 introspection compatible

📊 PERFORMANCE:

- Token Inspector: ~1-5ms par introspection (très rapide)
- Serveur OAuth2 externe: ~100-500ms (réseau + DB)

🔐 SÉCURITÉ:

- Tokens signés avec SECRET_KEY
- Introspection validée localement
- Protection timing attacks
- Expiration automatique
"""


# ============ DÉPLOIEMENT ============

"""
Production:

1. Déployer Token Inspector et ton Backend sur le même serveur:

   MÊME SERVEUR:
   - Port 8000: Token Inspector (oauth2_server.py)
   - Port 5000: Ton Backend (FastAPI)

   .env du backend:
   TOKEN_INTROSPECTION_URL=http://localhost:8000/oauth/introspect

   Ou serveurs différents:
   .env du backend:
   TOKEN_INTROSPECTION_URL=http://token-inspector.internal:8000/oauth/introspect

2. Partager la SECRET_KEY entre les deux:

   export SECRET_KEY="same-key-on-both-services"
"""


# ============ RÉSUMÉ TECHNIQUE ============

"""
Flow d'authentification avec Token Inspector:

1. Client:
   curl -X POST http://backend/api/data \
     -H "Authorization: Bearer eyJhbGc..."

2. Backend reçoit le token

3. Backend appelle Token Inspector:
   POST http://token-inspector:8000/oauth/introspect
   data: token=eyJhbGc...

4. Token Inspector:
   - Parse le JWT
   - Utilise token_validator.py pour vérifier la signature
   - Retourne {active: true, payload...}

5. Backend:
   - Reçoit {active: true}
   - Permet l'accès à l'utilisateur ✅

6. Client reçoit les données
"""
