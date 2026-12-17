"""Validation et extraction des JWT tokens."""

import jwt
from typing import Dict, Any, Tuple, Optional

from config import TokenConfig
from exceptions import (
    TokenError,
    TokenExpiredError,
    TokenInvalidSignatureError,
    TokenInvalidError,
)


class TokenValidator:
    """Responsable de la validation des JWT tokens."""

    def __init__(self, config: TokenConfig):
        self.config = config

    def validate(self, token: str) -> Tuple[bool, Optional[Dict[str, Any]], Optional[str]]:
        """
        Valide un JWT token et retourne son contenu.

        Args:
            token: Token JWT à valider

        Returns:
            Tuple (is_valid, payload, error_message)
        """
        try:
            payload = jwt.decode(
                token,
                self.config.secret_key,
                algorithms=[self.config.algorithm],
            )
            return True, payload, None
        except jwt.ExpiredSignatureError:
            return False, None, "⏱️  Token has expired"
        except jwt.InvalidSignatureError:
            return False, None, "🔐 Invalid token signature"
        except jwt.InvalidTokenError as e:
            return False, None, f"❌ Invalid token: {str(e)}"
        except Exception as e:
            return False, None, f"❌ Unexpected error: {str(e)}"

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
