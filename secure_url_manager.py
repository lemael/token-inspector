"""Manager centralisé pour tokens + URLs sécurisés."""

from typing import Dict, Any, Tuple, Optional

from config import TokenConfig
from token_manager import TokenManager
from url_inspector import URLInspector


class SecureURLManager:
    """Orchestrateur pour valider tokens ET URLs ensemble."""

    def __init__(self, config: TokenConfig):
        """
        Initialise le manager sécurisé.

        Args:
            config: Configuration TokenConfig
        """
        self.config = config
        self.token_manager = TokenManager(config)
        self.url_inspector = URLInspector(config)

    @classmethod
    def from_env(cls) -> "SecureURLManager":
        """Crée une instance en chargeant la configuration depuis l'environnement."""
        config = TokenConfig.from_env()
        return cls(config)

    def generate_secure_request(
        self, user_data: Dict[str, Any], url: str
    ) -> Tuple[str, str]:
        """
        Génère un token ET une URL signée pour une requête sécurisée.

        Args:
            user_data: Données utilisateur pour le token
            url: URL à signer

        Returns:
            Tuple (token, signed_url)
        """
        # Générer le token
        token = self.token_manager.generate_token(user_data)

        # Signer l'URL avec le token
        signed_url = self.url_inspector.sign_url(url, token)

        return token, signed_url

    def validate_secure_request(
        self, token: str, url: str
    ) -> Tuple[bool, Optional[Dict[str, Any]], Optional[str], Optional[str]]:
        """
        Valide à la fois le token ET l'URL.

        Args:
            token: Token JWT reçu
            url: URL signée reçue

        Returns:
            Tuple (is_valid, payload, clean_url, error_message)
        """
        # 1. Valider le token
        token_valid, payload, token_error = self.token_manager.validate_token(token)
        if not token_valid:
            return False, None, None, f"Token error: {token_error}"

        # 2. Valider l'URL avec le token
        url_valid, clean_url, url_error = self.url_inspector.validate_url(url, token)
        if not url_valid:
            return False, None, None, f"URL error: {url_error}"

        return True, payload, clean_url, None

    def validate_token_only(self, token: str) -> Tuple[bool, Optional[Dict[str, Any]], Optional[str]]:
        """Valide seulement le token."""
        return self.token_manager.validate_token(token)

    def validate_url_only(self, url: str, token: str = None) -> Tuple[bool, Optional[str], Optional[str]]:
        """Valide seulement l'URL."""
        return self.url_inspector.validate_url(url, token)
