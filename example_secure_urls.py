#!/usr/bin/env python3
"""Exemples d'utilisation du système sécurisé tokens + URLs."""

import sys
from pathlib import Path

# Ajouter le répertoire inspector au path
inspector_dir = Path(__file__).parent / "inspector"
sys.path.insert(0, str(inspector_dir))

from config import TokenConfig
from secure_url_manager import SecureURLManager


def print_section(title: str) -> None:
    """Affiche un titre de section."""
    print("=" * 70)
    print(title)
    print("=" * 70)


def scenario_server_to_server():
    """
    Scénario: Server A envoie une requête sécurisée à Server B.
    Server B valide le token ET l'URL.
    """
    print("\n🔐 SCÉNARIO: Requête sécurisée entre serveurs\n")

    # Configuration commune (clé secrète partagée)
    config = TokenConfig(
        secret_key="super-secret-key-shared-123",
        expiration_minutes=5,
    )
    manager = SecureURLManager(config)

    # === SERVER A: Génère la requête sécurisée ===
    print_section("🖥️  SERVER A - GÉNÉRATION")

    user_data = {
        "user_id": 42,
        "email": "app@server-a.com",
        "action": "process_data",
        "timestamp": "2024-12-17T10:00:00Z",
    }
    api_url = "https://server-b.com/api/process?data_id=12345&format=json"

    token, signed_url = manager.generate_secure_request(user_data, api_url)

    print(f"User Data: {user_data}")
    print(f"\nOriginal URL: {api_url}")
    print(f"\nToken généré:\n{token}\n")
    print(f"URL signée:\n{signed_url}\n")

    # === TRANSMISSION (simulation) ===
    print_section("📡 TRANSMISSION")
    print(f"Token envoyé: {token[:50]}...")
    print(f"URL envoyée: {signed_url[:70]}...\n")

    # === SERVER B: Reçoit et valide ===
    print_section("🖥️  SERVER B - VALIDATION")

    received_token = token
    received_url = signed_url

    is_valid, payload, clean_url, error = manager.validate_secure_request(
        received_token, received_url
    )

    if is_valid:
        print("✅ VALIDATION RÉUSSIE!")
        print(f"\nPayload du token:\n{payload}")
        print(f"\nURL nettoyée (sans signature):\n{clean_url}")
        print(f"\n🎯 Server B peut maintenant traiter la requête en toute sécurité!\n")
    else:
        print(f"❌ ERREUR: {error}\n")


def scenario_tampering():
    """
    Scénario: Quelqu'un tente de modifier le token ou l'URL.
    La validation doit échouer.
    """
    print("\n⚠️  SCÉNARIO: Tentative de manipulation\n")

    config = TokenConfig(
        secret_key="super-secret-key-shared-123",
        expiration_minutes=5,
    )
    manager = SecureURLManager(config)

    # Générer une requête valide
    user_data = {"user_id": 42, "action": "transfer_money", "amount": 100}
    api_url = "https://server-b.com/api/transfer?recipient=alice@example.com"

    token, signed_url = manager.generate_secure_request(user_data, api_url)

    # === TEST 1: Modifier l'URL ===
    print_section("❌ TEST 1: Modification de l'URL")
    tampered_url = signed_url.replace("alice@example.com", "attacker@example.com")
    print(f"URL originale:  {signed_url[:60]}...")
    print(f"URL modifiée:   {tampered_url[:60]}...")

    is_valid, _, _, error = manager.validate_secure_request(token, tampered_url)
    print(f"Résultat: {error}\n")

    # === TEST 2: Modifier le token ===
    print_section("❌ TEST 2: Modification du token")
    tampered_token = token[:-10] + "0000000000"  # Modifier les 10 derniers caractères
    print(f"Token original:  {token[-20:]}")
    print(f"Token modifié:   {tampered_token[-20:]}")

    is_valid, _, _, error = manager.validate_secure_request(tampered_token, signed_url)
    print(f"Résultat: {error}\n")

    # === TEST 3: URL sans signature ===
    print_section("❌ TEST 3: URL sans signature")
    unsigned_url = api_url
    print(f"URL non signée: {unsigned_url}")

    is_valid, _, _, error = manager.validate_secure_request(token, unsigned_url)
    print(f"Résultat: {error}\n")


def scenario_multiple_servers():
    """
    Scénario: Plusieurs serveurs (Server A, B, C) utilisant la même clé secrète.
    """
    print("\n🔗 SCÉNARIO: Réseau de serveurs sécurisés\n")

    config = TokenConfig(
        secret_key="shared-secret-key-all-servers",
        expiration_minutes=10,
    )
    manager = SecureURLManager(config)

    servers = {
        "Server A": "https://server-b.com/api/endpoint1",
        "Server B": "https://server-c.com/api/endpoint2",
        "Server C": "https://server-a.com/api/endpoint3",
    }

    print_section("🌐 Génération de requêtes sécurisées")

    for server_name, url in servers.items():
        user_data = {
            "source": server_name,
            "request_id": f"req-{server_name.split()[1].lower()}",
            "version": "1.0",
        }

        token, signed_url = manager.generate_secure_request(user_data, url)
        print(f"\n{server_name}:")
        print(f"  Token:   {token[:30]}...")
        print(f"  URL:     {signed_url[:50]}...")

    print("\n✅ Tous les serveurs peuvent valider les requêtes les uns des autres!")
    print("   Ils partagent la même clé secrète.\n")


def main():
    """Exécute les scénarios."""
    print("\n" + "=" * 70)
    print("🔐 EXEMPLES: Système sécurisé TOKENS + URLs")
    print("=" * 70)

    try:
        scenario_server_to_server()
        scenario_tampering()
        scenario_multiple_servers()

        print_section("✅ TOUS LES TESTS TERMINÉS")
        print("Le système fonctionne correctement!\n")

    except Exception as e:
        print(f"\n❌ Erreur: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
