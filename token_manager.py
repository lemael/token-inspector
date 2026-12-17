"""Manager centralisé pour la gestion des JWT tokens."""

from typing import Dict, Any, Tuple, Optional

from config import TokenConfig
from token_generator import TokenGenerator
from token_validator import TokenValidator


class TokenManager:
    """Orchestrateur principal pour la gestion des JWT tokens."""

    def __init__(self, config: TokenConfig):
        """
        Initialise le manager avec une configuration.

        Args:
            config: Configuration TokenConfig
        """
        self.config = config
        self.generator = TokenGenerator(config)
        self.validator = TokenValidator(config)

    @classmethod
    def from_env(cls) -> "TokenManager":
        """Crée une instance en chargeant la configuration depuis l'environnement."""
        config = TokenConfig.from_env()
        return cls(config)

    def generate_token(self, payload: Dict[str, Any]) -> str:
        """Génère un nouveau token JWT."""
        return self.generator.generate(payload)

    def validate_token(self, token: str) -> Tuple[bool, Optional[Dict[str, Any]], Optional[str]]:
        """Valide un token JWT."""
        return self.validator.validate(token)

    def refresh_token(self, old_token: str) -> Tuple[bool, Optional[str], Optional[str]]:
        """
        Renouvelle un token valide (génère un nouveau avec les mêmes données).

        Args:
            old_token: Ancien token JWT

        Returns:
            Tuple (success, new_token, error_message)
        """
        is_valid, payload, error = self.validator.validate(old_token)

        if not is_valid:
            return False, None, error

        payload.pop("iat", None)
        payload.pop("exp", None)

        new_token = self.generator.generate(payload)
        return True, new_token, None

    def extract_payload(self, token: str) -> Tuple[bool, Optional[Dict[str, Any]], Optional[str]]:
        """Extrait les données du token sans valider la signature."""
        return self.validator.extract_payload(token)
