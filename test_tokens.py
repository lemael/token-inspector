#!/usr/bin/env python3
"""Script pour tester le système de tokens - à exécuter depuis le répertoire parent."""

import sys
from pathlib import Path

# Ajouter le répertoire inspector au path
inspector_dir = Path(__file__).parent / "inspector"
sys.path.insert(0, str(inspector_dir))

from config import TokenConfig
from token_manager import TokenManager


def print_section(title: str) -> None:
    """Affiche un titre de section."""
    print("=" * 50)
    print(title)
    print("=" * 50)


def main():
    """Démontre les principales fonctionnalités."""
    print("\n🚀 DÉMARRAGE DU TEST TOKEN INSPECTOR\n")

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
    else:
        print(f"Erreur: {error}\n")

    # 4. Renouveler le token
    print_section("🔄 RENOUVELER LE TOKEN")
    success, new_token, error = manager.refresh_token(token)
    if success:
        print(f"Nouveau token:\n{new_token}\n")
    else:
        print(f"Erreur: {error}\n")

    # 5. Tester avec un token invalide
    print_section("❌ TESTER AVEC UN TOKEN INVALIDE")
    invalid_token = "invalid.token.here"
    is_valid, payload, error = manager.validate_token(invalid_token)
    print(f"Résultat: {error}\n")

    print("=" * 50)
    print("✅ TEST TERMINÉ")
    print("=" * 50)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ Erreur lors de l'exécution: {e}", file=sys.stderr)
        sys.exit(1)
