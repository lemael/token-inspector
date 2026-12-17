#!/usr/bin/env python3
"""
INTÉGRATION: Comment utiliser le serveur OAuth2 d'introspection avec ton backend
"""

# ============ AVANT (Ton code actuel) ============

"""
app/services/auth_service.py

import httpx
import os

TOKEN_INTROSPECTION_URL = os.getenv("TOKEN_INTROSPECTION_URL")
INTROSPECTION_TOKEN = os.getenv("INTROSPECTION_TOKEN")
DEV_MODE = os.getenv("DEV_MODE", "false").lower() == "true"


async def validate_access_token(token: str):
    if DEV_MODE:
        return {"active": True, "token": token, "scope": "read write"}

    if not TOKEN_INTROSPECTION_URL:
        raise RuntimeError("TOKEN_INTROSPECTION_URL is not configured")

    headers = {}
    if INTROSPECTION_TOKEN:
        headers["Authorization"] = f"Bearer {INTROSPECTION_TOKEN}"

    async with httpx.AsyncClient() as client:
        response = await client.post(
            TOKEN_INTROSPECTION_URL,
            data={"token": token},
            headers=headers,
            timeout=10.0
        )

        response.raise_for_status()
        token_data = response.json()

        if not token_data.get("active", False):
            return None

        return token_data
"""


# ============ APRÈS (Reste EXACTEMENT PAREIL!) ============

"""
✅ Ton code auth_service.py ne change PAS!

La seule différence:

AVANT:
  TOKEN_INTROSPECTION_URL = "https://oauth2-server.com/oauth/introspect"

APRÈS:
  TOKEN_INTROSPECTION_URL = "http://localhost:8000/oauth/introspect"

C'est tout! Le serveur d'introspection change, pas ton code!
"""


# ============ SETUP (3 étapes) ============

"""
1️⃣  DÉMARRER Token Inspector (serveur OAuth2)

Terminal 1:

export SECRET_KEY="ma-cle-secrete"
export JWT_ALGORITHM="HS256"
export JWT_EXPIRATION_MINUTES="60"
python oauth2_server.py

Output:
🚀 Token Inspector OAuth2 Introspection Server
📌 Endpoints:
  POST /oauth/introspect        - Vérifier un token
  POST /oauth/token             - Générer un token
  GET  /health                  - Health check

📚 Documentation: http://localhost:8000/docs


2️⃣  CONFIGURER ton backend (.env)

TOKEN_INTROSPECTION_URL=http://localhost:8000/oauth/introspect
INTROSPECTION_TOKEN=  # (optionnel)
SECRET_KEY="ma-cle-secrete"  # MÊME CLÉ que le serveur!
DEV_MODE=false

# Les autres variables restent pareil...


3️⃣  LANCER ton backend

Terminal 2:

export TOKEN_INTROSPECTION_URL="http://localhost:8000/oauth/introspect"
export SECRET_KEY="ma-cle-secrete"
uvicorn app.main:app --reload
"""


# ============ FLUX COMPLET ============

"""
Client Request:
  curl -X GET http://localhost:5000/api/data \
    -H "Authorization: Bearer eyJhbG..."

↓

Ton Backend (app/security/dependencies.py):
  token = credentials.credentials

↓

Ton Backend appelle Token Inspector:
  POST http://localhost:8000/oauth/introspect
  data: token=eyJhbG...

↓

Token Inspector (oauth2_server.py):
  - Parse le JWT
  - Utilise token_validator.py pour vérifier la signature
  - Répond: {active: true, user_id: 42, ...}

↓

Ton Backend:
  if token_data["active"]:
      # Autorise l'accès ✅
      return {"data": "..."}
  else:
      # Rejette la requête
      return {"error": "Unauthorized"}

↓

Client Response:
  ✅ Données reçues (ou ❌ 401 Unauthorized)
"""


# ============ TEST RAPIDE ============

"""
Vérifier que tout fonctionne:

Terminal 3:

# 1. Générer un token depuis Token Inspector
TOKEN=$(curl -s -X POST http://localhost:8000/oauth/token \
  -d "grant_type=password&username=alice@example.com&password=secret" | jq -r '.access_token')

echo "Token: $TOKEN"

# 2. Vérifier le token avec Token Inspector
curl -X POST http://localhost:8000/oauth/introspect \
  -d "token=$TOKEN"

# Response: {active: true, ...}

# 3. Utiliser le token avec ton backend
curl -X GET http://localhost:5000/api/protected \
  -H "Authorization: Bearer $TOKEN"

# Response: ✅ Données protégées
"""


# ============ RÉSUMÉ ============

"""
✅ TON CODE N'CHANGE PAS

La seule chose qui change:
  TOKEN_INTROSPECTION_URL = "http://localhost:8000/oauth/introspect"

Tout le reste fonctionne exactement pareil!

🔐 Avantages:
  - Pas de dépendance à un serveur OAuth2 externe
  - Tokens vérifiés localement (rapide: 1-5ms)
  - Même SECRET_KEY partout
  - Peut être déployé ensemble
  - Zéro breaking change
"""
