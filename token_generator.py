"""Génération des JWT tokens."""

import jwt
from datetime import datetime, timedelta
from typing import Dict, Any

from config import TokenConfig


class TokenGenerator:
    """Responsable de la génération des JWT tokens."""

    def __init__(self, config: TokenConfig):
        self.config = config

    def generate(self, payload: Dict[str, Any]) -> str:
        """
        Génère un JWT token signé.

        Args:
            payload: Données à inclure dans le token (ex: {'user_id': 123, 'role': 'admin'})

        Returns:
            Token JWT encodé
        """
        exp_time = datetime.utcnow() + timedelta(minutes=self.config.expiration_minutes)

        token_payload = {
            **payload,
            "iat": datetime.utcnow(),
            "exp": exp_time,
        }

        token = jwt.encode(
            token_payload,
            self.config.secret_key,
            algorithm=self.config.algorithm,
        )
        return token
