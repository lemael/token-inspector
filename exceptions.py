"""Exceptions personnalisées pour le système de tokens."""


class TokenError(Exception):
    """Exception de base pour les erreurs de tokens."""

    pass


class TokenExpiredError(TokenError):
    """Le token a expiré."""

    pass


class TokenInvalidSignatureError(TokenError):
    """La signature du token est invalide."""

    pass


class TokenInvalidError(TokenError):
    """Le token est invalide."""

    pass


class TokenConfigError(TokenError):
    """Erreur de configuration du système de tokens."""

    pass
