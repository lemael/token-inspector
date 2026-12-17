#!/usr/bin/env python3
"""
Token Inspector devient le serveur OAuth2 d'introspection
Remplace TOKEN_INTROSPECTION_URL par http://localhost:8000/oauth/introspect
"""

from fastapi import FastAPI, HTTPException, status, Form
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional, Dict, Any

from token_manager import TokenManager
from token_validator import TokenValidator
from config import TokenConfig

app = FastAPI(title="Token Inspector - OAuth2 Introspection Server")

# Initialiser le validator
config = TokenConfig.from_env()
validator = TokenValidator(config)


# ============ MODELS ============

class IntrospectionRequest(BaseModel):
    """
    Format OAuth2 standard pour l'introspection.

    Doc: https://tools.ietf.org/html/rfc7662
    """
    token: str
    token_type_hint: Optional[str] = "access_token"


class IntrospectionResponse(BaseModel):
    """
    Réponse OAuth2 standard pour l'introspection.
    """
    active: bool
    scope: Optional[str] = None
    client_id: Optional[str] = None
    username: Optional[str] = None
    token_type: Optional[str] = None
    exp: Optional[int] = None
    iat: Optional[int] = None
    sub: Optional[str] = None
    aud: Optional[str] = None
    iss: Optional[str] = None
    jti: Optional[str] = None


# ============ ENDPOINT D'INTROSPECTION OAUTH2 ============

@app.post("/oauth/introspect", response_model=IntrospectionResponse)
async def introspect_token(
    token: str = Form(...),
    token_type_hint: Optional[str] = Form(default="access_token")
) -> IntrospectionResponse:
    """
    🔐 Endpoint d'introspection OAuth2 standard (RFC 7662).

    Accepte les paramètres en form-data (standard OAuth2).

    Exemple cURL:
        curl -X POST http://localhost:8000/oauth/introspect \
          -H "Content-Type: application/x-www-form-urlencoded" \
          -d "token=eyJhbG..."
    """

    # Valider le token
    is_valid, payload, error = validator.validate(token)

    if not is_valid:
        # Retourner inactive si le token est invalide
        return IntrospectionResponse(active=False)

    # Construire la réponse OAuth2
    return IntrospectionResponse(
        active=True,
        scope=payload.get("scope", "read write"),
        client_id=payload.get("client_id"),
        username=payload.get("email", payload.get("user_id")),
        token_type="Bearer",
        exp=payload.get("exp"),
        iat=payload.get("iat"),
        sub=str(payload.get("user_id", payload.get("sub"))),
        aud=payload.get("aud"),
        iss=payload.get("iss"),
        jti=payload.get("jti"),
        # Ajouter les données utilisateur (exclure les champs déjà traités)
        **{k: v for k, v in payload.items()
           if k not in ["exp", "iat", "sub", "aud", "iss", "jti", "client_id", "scope", "email", "user_id"]}
    )


# ============ ENDPOINT DE GÉNÉRATION DE TOKEN ============

@app.post("/oauth/token")
async def generate_token(
    grant_type: str = "password",
    username: Optional[str] = None,
    password: Optional[str] = None,
    client_id: Optional[str] = None,
    client_secret: Optional[str] = None,
):
    """
    🔐 Endpoint de génération de token OAuth2 (Resource Owner Password Flow).

    Usage:
        curl -X POST http://localhost:8000/oauth/token \
          -d "grant_type=password&username=user@example.com&password=pass"

    Retour:
        {
            "access_token": "eyJhbG...",
            "token_type": "Bearer",
            "expires_in": 3600,
            "scope": "read write"
        }
    """

    if grant_type != "password":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unsupported grant_type"
        )

    if not username or not password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Missing username or password"
        )

    # Vérifier les credentials (à adapter avec ta logique)
    # Pour l'exemple, on accepte n'importe quel user
    user_data = {
        "user_id": hash(username) % 10000,  # ID basé sur le username
        "email": username,
        "scope": "read write",
        "client_id": client_id or "default"
    }

    # Générer le token
    manager = TokenManager(config)
    token = manager.generate_token(user_data)

    return {
        "access_token": token,
        "token_type": "Bearer",
        "expires_in": config.expiration_minutes * 60,
        "scope": "read write"
    }


# ============ ENDPOINT DE HEALTH CHECK ============

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "Token Inspector OAuth2"}


# ============ ENDPOINT DE DEBUG (optionnel) ============

@app.post("/debug/validate")
async def debug_validate(token: str) -> Dict[str, Any]:
    """
    🔧 Endpoint de debug pour valider et afficher les détails du token.

    Usage:
        curl -X POST http://localhost:8000/debug/validate \
          -H "Content-Type: application/json" \
          -d '{"token": "eyJhbG..."}'
    """
    is_valid, payload, error = validator.validate(token)

    return {
        "valid": is_valid,
        "payload": payload,
        "error": error
    }


if __name__ == "__main__":
    import uvicorn
    import os

    port = int(os.getenv("PORT", "8000"))

    print("🚀 Token Inspector OAuth2 Introspection Server")
    print(f"📌 Listening on port {port}")
    print("📌 Endpoints:")
    print("  POST /oauth/introspect        - Vérifier un token")
    print("  POST /oauth/token             - Générer un token")
    print("  GET  /health                  - Health check")
    print("  POST /debug/validate          - Debug (affiche les détails)")
    print("\n📊 À utiliser dans ton backend:")
    print("  TOKEN_INTROSPECTION_URL=http://localhost:8000/oauth/introspect")
    print("\n📚 Documentation: http://localhost:8000/docs")

    uvicorn.run(app, host="0.0.0.0", port=port)
