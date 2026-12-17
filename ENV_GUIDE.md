# 📋 Fichiers `.env` expliqués

## 3 fichiers `.env` pour 3 usages

| Fichier | Usage | Contient | Committer? |
|---------|-------|----------|-----------|
| **.env.example** | Template | Exemple de valeurs | ✅ OUI |
| **.env.local** | Développement local | Vos vraies valeurs | ❌ NON |
| **.env** | Héritage (optionnel) | Anciennes valeurs | ❌ NON |

## 📌 Comprendre la hiérarchie

```
.env.example      ← Template de référence (committer)
     ↓
  copier
     ↓
.env.local        ← Vos vrais secrets (NE PAS committer)
     ↓
docker-compose.yml charge automatiquement .env.local
```

## ✅ Fusion effectuée

Votre ancien `.env` a été fusionné dans `.env.local`:

```
Ancien .env:
- SECRET_KEY=your_secret_key_here
- JWT_ALGORITHM=HS256

Nouveau .env.local: (fusion)
- SECRET_KEY=your_secret_key_here ← conservé
- JWT_ALGORITHM=HS256             ← conservé
- JWT_EXPIRATION_MINUTES=60       ← ajouté
- DEBUG=false                      ← ajouté
```

## 🛡️ Protection Git

Vérifiez que `.gitignore` protège vos secrets:

```bash
# Les 2 fichiers avec secrets DOIVENT être ignorés
grep "^\.env" .gitignore
# Output:
# .env
# .env.local
# .env.*.local
# .env.production.local
```

## 🚀 Utilisation

### Pour développer localement
```bash
# Votre .env.local est chargé automatiquement
docker-compose up
```

### Pour git
```bash
# .env.example est committer (c'est le template)
git add .env.example
git commit -m "Add env template"

# .env.local n'est JAMAIS committer
git add .
# Vérifier que .env.local n'est pas dans la liste
git status
```

### Pour Railway
```bash
# Ne pas utiliser .env
# Ajouter directement via le dashboard Railway
# Variables → Add Variable
```

## 📝 Workflow git propre

```bash
# 1. Ajouter juste le template
git add .env.example

# 2. Vérifier que .env.local est ignoré
git status
# Ne doit PAS montrer .env.local

# 3. Committer
git commit -m "Add environment configuration"

# 4. Pousser
git push origin main
```

## ✨ Résumé

✅ **.env.example** → Committer (c'est le template)
✅ **.env.local** → Votre développement local (NE PAS committer)
✅ **docker-compose.yml** → Charge `.env.local` automatiquement

Voilà! Structure de sécurité complète! 🔐
