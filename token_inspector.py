import jwt
import os
from datetime import datetime, timedelta
from typing import Dict, Any, Optional, Tuple


class TokenInspector:
    """Génère et valide les JWT tokens pour l'authentification API."""

    def __init__(
        self,
        secret_key: str = None,
        algorithm: str = "HS256",
        expiration_minutes: int = 60,
    ):
        """
        Initialise l'inspector de tokens.

        Args:
            secret_key: Clé secrète pour signer les tokens (défaut: variable d'env SECRET_KEY)
            algorithm: Algorithme de signature JWT (défaut: HS256)
            expiration_minutes: Durée de vie du token en minutes (défaut: 60)
        """
        self.secret_key = secret_key or os.getenv("SECRET_KEY", "your-secret-key-change-me")
        self.algorithm = algorithm
        self.expiration_minutes = expiration_minutes

        if not self.secret_key or self.secret_key == "your-secret-key-change-me":
            raise ValueError("❌ SECRET_KEY must be set and cannot be the default value")

    def generate_token(self, payload: Dict[str, Any]) -> str:
        """
        Génère un JWT token signé.

        Args:
            payload: Données à inclure dans le token (ex: {'user_id': 123, 'role': 'admin'})

        Returns:
            Token JWT encodé
        """
        # Ajouter l'expiration automatiquement
        exp_time = datetime.utcnow() + timedelta(minutes=self.expiration_minutes)

        token_payload = {
            **payload,
            "iat": datetime.utcnow(),
            "exp": exp_time,
        }

        token = jwt.encode(token_payload, self.secret_key, algorithm=self.algorithm)
        return token

    def validate_token(self, token: str) -> Tuple[bool, Optional[Dict[str, Any]], Optional[str]]:
        """
        Valide un JWT token et retourne son contenu.

        Args:
            token: Token JWT à valider

        Returns:
            Tuple (is_valid, payload, error_message)
            - is_valid: True si le token est valide
            - payload: Contenu du token si valide, None sinon
            - error_message: Message d'erreur si invalide, None sinon
        """
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            return True, payload, None
        except jwt.ExpiredSignatureError:
            return False, None, "⏱️  Token has expired"
        except jwt.InvalidSignatureError:
            return False, None, "🔐 Invalid token signature"
        except jwt.InvalidTokenError as e:
            return False, None, f"❌ Invalid token: {str(e)}"
        except Exception as e:
            return False, None, f"❌ Unexpected error: {str(e)}"

    def refresh_token(self, old_token: str) -> Tuple[bool, Optional[str], Optional[str]]:
        """
        Renouvelle un token valide (génère un nouveau avec les mêmes données).

        Args:
            old_token: Ancien token JWT

        Returns:
            Tuple (success, new_token, error_message)
        """
        is_valid, payload, error = self.validate_token(old_token)

        if not is_valid:
            return False, None, error

        # Retirer les données sensibles avant de générer un nouveau token
        payload.pop("iat", None)
        payload.pop("exp", None)

        new_token = self.generate_token(payload)
        return True, new_token, None

    def extract_payload(self, token: str) -> Tuple[bool, Optional[Dict[str, Any]], Optional[str]]:
        """
        Extrait les données du token sans valider la signature (utile pour le debug).

        Args:
            token: Token JWT

        Returns:
            Tuple (success, payload, error_message)
        """
        try:
            payload = jwt.decode(token, options={"verify_signature": False})
            return True, payload, None
        except Exception as e:
            return False, None, f"❌ Could not decode token: {str(e)}"


# Exemple d'utilisation
if __name__ == "__main__":
    # Créer l'inspector
    inspector = TokenInspector(secret_key="super-secret-key-123", expiration_minutes=1)

    # 1. Générer un token
    print("=" * 50)
    print("🔑 GÉNÉRER UN TOKEN")
    print("=" * 50)
    user_data = {"user_id": 42, "email": "user@example.com", "role": "admin"}
    token = inspector.generate_token(user_data)
    print(f"Token généré:\n{token}\n")

    # 2. Valider le token
    print("=" * 50)
    print("✅ VALIDER LE TOKEN")
    print("=" * 50)
    is_valid, payload, error = inspector.validate_token(token)
    if is_valid:
        print(f"✓ Token valide!")
        print(f"Payload: {payload}\n")
    else:
        print(f"✗ Erreur: {error}\n")

    # 3. Extraire les données sans validation
    print("=" * 50)
    print("📋 EXTRAIRE LES DONNÉES (sans validation)")
    print("=" * 50)
    success, payload, error = inspector.extract_payload(token)
    if success:
        print(f"Données extraites: {payload}\n")

    # 4. Renouveler le token
    print("=" * 50)
    print("🔄 RENOUVELER LE TOKEN")
    print("=" * 50)
    success, new_token, error = inspector.refresh_token(token)
    if success:
        print(f"Nouveau token:\n{new_token}\n")

    # 5. Tester avec un token invalide
    print("=" * 50)
    print("❌ TESTER AVEC UN TOKEN INVALIDE")
    print("=" * 50)
    invalid_token = "invalid.token.here"
    is_valid, payload, error = inspector.validate_token(invalid_token)
    print(f"Résultat: {error}\n")
