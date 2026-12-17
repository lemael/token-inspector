"""Exemples d'utilisation du système de gestion de tokens."""

from token_manager import TokenManager
from config import TokenConfig


def print_section(title: str) -> None:
    """Affiche un titre de section."""
    print("=" * 50)
    print(title)
    print("=" * 50)


def main():
    """Démontre les principales fonctionnalités."""
    # Créer le manager avec configuration personnalisée
    config = TokenConfig(
        secret_key="super-secret-key-123",
        expiration_minutes=1,
    )
    manager = TokenManager(config)

    # 1. Générer un token
    print_section("🔑 GÉNÉRER UN TOKEN")
    user_data = {"user_id": 42, "email": "user@example.com", "role": "admin"}
    token = manager.generate_token(user_data)
    print(f"Token généré:\n{token}\n")

    # 2. Valider le token
    print_section("✅ VALIDER LE TOKEN")
    is_valid, payload, error = manager.validate_token(token)
    if is_valid:
        print(f"✓ Token valide!")
        print(f"Payload: {payload}\n")
    else:
        print(f"✗ Erreur: {error}\n")

    # 3. Extraire les données sans validation
    print_section("📋 EXTRAIRE LES DONNÉES (sans validation)")
    success, payload, error = manager.extract_payload(token)
    if success:
        print(f"Données extraites: {payload}\n")

    # 4. Renouveler le token
    print_section("🔄 RENOUVELER LE TOKEN")
    success, new_token, error = manager.refresh_token(token)
    if success:
        print(f"Nouveau token:\n{new_token}\n")

    # 5. Tester avec un token invalide
    print_section("❌ TESTER AVEC UN TOKEN INVALIDE")
    invalid_token = "invalid.token.here"
    is_valid, payload, error = manager.validate_token(invalid_token)
    print(f"Résultat: {error}\n")


if __name__ == "__main__":
    main()
