"""Configuration et constantes pour le système de tokens JWT."""

import os
from dataclasses import dataclass


@dataclass
class TokenConfig:
    """Configuration des paramètres JWT."""

    secret_key: str
    algorithm: str = "HS256"
    expiration_minutes: int = 60

    @classmethod
    def from_env(cls) -> "TokenConfig":
        """Charge la configuration depuis les variables d'environnement."""
        secret_key = os.getenv("SECRET_KEY", "").strip()

        # Accepter une clé par défaut pour les tests CI/CD uniquement
        if not secret_key:
            if os.getenv("CI") or os.getenv("GITHUB_ACTIONS"):
                secret_key = "ci-test-key-not-for-production"
            else:
                raise ValueError("❌ SECRET_KEY must be set in environment variables")

        return cls(
            secret_key=secret_key,
            algorithm=os.getenv("JWT_ALGORITHM", "HS256"),
            expiration_minutes=int(os.getenv("JWT_EXPIRATION_MINUTES", "60")),
        )
