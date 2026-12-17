# Token Inspector - Dokumentation

Professionelles System zur Verwaltung von JWT-Tokens mit modularer Architektur.

## Projektstruktur

```
inspector/
├── __init__.py              # Öffentliche Exporte des Pakets
├── config.py                # Konfiguration und Konstanten
├── exceptions.py            # Benutzerdefinierte Exceptions
├── token_generator.py       # Token-Generierung
├── token_validator.py       # Validierung und Extraktion
├── token_manager.py         # Haupt-Orchestrierung
└── example.py               # Verwendungsbeispiele
```

## Module

### `config.py`
Zentralisierte Verwaltung der JWT-Konfiguration.

```python
from config import TokenConfig

# Aus der Umgebung
config = TokenConfig.from_env()

# Oder manuell
config = TokenConfig(
    secret_key="dein-geheimer-schlüssel",
    algorithm="HS256",
    expiration_minutes=60
)
```

### `exceptions.py`
Spezifische Exceptions für besseres Fehlerhandling.

```python
from exceptions import (
    TokenError,
    TokenExpiredError,
    TokenInvalidSignatureError,
    TokenInvalidError,
    TokenConfigError
)
```

### `token_generator.py`
Zuständig für die Erstellung von JWT-Tokens.

```python
from token_generator import TokenGenerator
from config import TokenConfig

config = TokenConfig(secret_key="secret")
generator = TokenGenerator(config)
token = generator.generate({"user_id": 123})
```

### `token_validator.py`
Validierung und Extraktion von Payloads.

```python
from token_validator import TokenValidator

validator = TokenValidator(config)

# Vollständige Validierung
is_valid, payload, error = validator.validate(token)

# Extraktion ohne Validierung (Debug)
success, payload, error = validator.extract_payload(token)
```

### `token_manager.py`
Haupteinstiegspunkt, der alle Services orchestriert.

```python
from token_manager import TokenManager

# Konfiguration aus der Umgebung
manager = TokenManager.from_env()

# Oder mit benutzerdefinierter Konfiguration
manager = TokenManager(config)

# Verwendung
token = manager.generate_token({"user_id": 123})
is_valid, payload, error = manager.validate_token(token)
success, new_token, error = manager.refresh_token(token)
payload_data = manager.extract_payload(token)
```

## Verwendung

### Installation der Abhängigkeiten
```bash
pip install pyjwt
```

### Konfiguration über Umgebungsvariablen
```bash
export SECRET_KEY="dein-geheimer-schlüssel"
export JWT_ALGORITHM="HS256"
export JWT_EXPIRATION_MINUTES="60"
```

### Verwendungsbeispiel
```python
from token_manager import TokenManager

# Manager erstellen
manager = TokenManager.from_env()

# Token generieren
user_data = {"user_id": 42, "role": "admin"}
token = manager.generate_token(user_data)

# Token validieren
is_valid, payload, error = manager.validate_token(token)
if is_valid:
    print(f"Token gültig: {payload}")
else:
    print(f"Fehler: {error}")

# Token aktualisieren
success, new_token, error = manager.refresh_token(token)
```

## Vorteile dieser Architektur

✅ **Single Responsibility** - Jede Klasse hat eine Verantwortung
✅ **Testbarkeit** - Leicht jeden Modul unabhängig zu testen
✅ **Wartbarkeit** - Gut organisierter und verständlicher Code
✅ **Wiederverwendbarkeit** - Entkoppelte und wiederverwendbare Komponenten
✅ **Erweiterbarkeit** - Leicht neue Funktionen hinzufügen
✅ **Flexible Konfiguration** - Unterstützung für Umgebungsvariablen und benutzerdefinierte Konfiguration

## Ausführung der Beispiele
```bash
python example.py
```
