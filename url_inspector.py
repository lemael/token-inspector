"""Validation et signature des URLs avec HMAC."""

import hmac
import hashlib
from typing import Tuple, Optional
from urllib.parse import urlencode, parse_qs, urlparse

from config import TokenConfig


class URLInspector:
    """Responsable de la validation et signature des URLs."""

    def __init__(self, config: TokenConfig):
        self.config = config

    def sign_url(self, url: str, token: str = None) -> str:
        """
        Signe une URL avec HMAC pour garantir son intégrité.

        Args:
            url: L'URL à signer
            token: Token optionnel à inclure dans la signature

        Returns:
            URL signée avec un paramètre 'signature'
        """
        # Créer la clé HMAC à partir du token et de la clé secrète
        signing_data = f"{url}:{token or ''}"
        signature = hmac.new(
            self.config.secret_key.encode(),
            signing_data.encode(),
            hashlib.sha256,
        ).hexdigest()

        # Ajouter la signature à l'URL
        separator = "&" if "?" in url else "?"
        signed_url = f"{url}{separator}signature={signature}"

        return signed_url

    def validate_url(
        self, url: str, token: str = None
    ) -> Tuple[bool, Optional[str], Optional[str]]:
        """
        Valide une URL signée et retourne l'URL nettoyée.

        Args:
            url: URL signée (avec paramètre 'signature')
            token: Token optionnel utilisé lors de la signature

        Returns:
            Tuple (is_valid, clean_url, error_message)
        """
        try:
            # Parser l'URL pour extraire la signature
            parsed = urlparse(url)
            query_params = parse_qs(parsed.query)

            if "signature" not in query_params:
                return False, None, "❌ URL signature missing"

            provided_signature = query_params["signature"][0]

            # Reconstruire l'URL sans la signature pour validation
            clean_url = url.split("?signature=")[0]
            if "&signature=" in url:
                clean_url = url.split("&signature=")[0]

            # Recalculer la signature
            signing_data = f"{clean_url}:{token or ''}"
            expected_signature = hmac.new(
                self.config.secret_key.encode(),
                signing_data.encode(),
                hashlib.sha256,
            ).hexdigest()

            # Comparer les signatures (timing-safe comparison)
            if not hmac.compare_digest(provided_signature, expected_signature):
                return False, None, "🔐 Invalid URL signature"

            return True, clean_url, None

        except Exception as e:
            return False, None, f"❌ Error validating URL: {str(e)}"

    def extract_url_params(self, url: str) -> Tuple[bool, dict, Optional[str]]:
        """
        Extrait les paramètres d'une URL.

        Args:
            url: L'URL à parser

        Returns:
            Tuple (success, params_dict, error_message)
        """
        try:
            parsed = urlparse(url)
            params = parse_qs(parsed.query)
            # Convertir les listes en valeurs simples
            clean_params = {k: v[0] if len(v) == 1 else v for k, v in params.items()}
            return True, clean_params, None
        except Exception as e:
            return False, {}, f"❌ Error parsing URL: {str(e)}"
