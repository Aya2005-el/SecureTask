# SecureTask

Application Flask de gestion de tâches (inscription, connexion, tâches par utilisateur),
support d'une chaîne CI/CD DevSecOps. PFA CIR 2026-2027.

## Lancer l'application

    docker compose up --build
    # http://localhost:5000

Variable optionnelle : `SECRET_KEY` (sinon une clé temporaire est générée).

## Tests en local

    python3 -m venv .venv && source .venv/bin/activate
    pip install -r requirements-dev.txt
    python -m pytest -v
    flake8 app tests run.py --max-line-length=100
    pre-commit install

## Pipeline (GitHub Actions)

| Workflow | Contrôles | Mode |
|---|---|---|
| CI | lint, tests, Bandit, build | bloquant (requis) |
| Security | Gitleaks, Trivy fichiers | bloquant (requis) ; Semgrep en alerte |
| Container | Trivy image bloquant ; Hadolint, SBOM en alerte | voir workflow |
| Sign | publication ghcr.io, signature Cosign, vérification | bloquant |
| IaC | Checkov sur `infra/` | alerte |
| DAST | OWASP ZAP baseline | alerte |

La branche `main` est protégée : Pull Request obligatoire, checks requis verts.
Les actions sont épinglées par SHA et mises à jour par Dependabot.

## Guide développeur

1. Créer une branche, jamais de commit direct sur `main`.
2. Ouvrir une Pull Request et attendre les checks requis.
3. Un check rouge se corrige dans la même branche.
4. Ne jamais committer de secret, même de test : il reste dans l'historique.
5. Exceptions : `.trivyignore` ou `.gitleaksignore`, avec justification et date.

Politique complète : `docs/politique-securite.md`.
