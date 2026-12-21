# Politique de sécurité du pipeline

## Seuils
| Contrôle | Seuil | Action |
|---|---|---|
| Gitleaks | tout secret détecté | bloque la fusion |
| Trivy dépendances | HIGH, CRITICAL | bloque la fusion |
| Trivy image | HIGH, CRITICAL avec correctif disponible | bloque le job Container |
| Tests, lint, Bandit | tout échec | bloque la fusion |
| Semgrep, Hadolint, Checkov, ZAP | toute alerte | alerte, revue manuelle |

Principe : démarrage en mode alerte, puis blocage sur les sévérités hautes et critiques.

## Exceptions
Toute exception est écrite dans `.trivyignore` ou `.gitleaksignore` avec : identifiant, justification, date, responsable, date de réexamen. Aucune exception sans trace dans Git.

## Faux positifs
1. Vérifier l'alerte dans le rapport (artifact du run).
2. Si elle est fausse, ajouter l'exception justifiée.
3. Si elle est réelle, corriger dans une branche, puis nouvelle Pull Request.

## Délais de correction cibles
CRITICAL : immédiat. HIGH : 7 jours. Autres : revue lors de la mise à jour hebdomadaire Dependabot.

## Protection de la chaîne
Branche `main` protégée, actions épinglées par SHA, permissions minimales par workflow, signature Cosign sans clé (OIDC), Dependabot hebdomadaire.

## Résultat DAST (OWASP ZAP baseline)
| Niveau | Avant correction | Après correction |
|---|---|---|
| High | 0 | 0 |
| Medium | 1 | 0 |
| Low | 4 | 0 |
| Informational | 5 | 5 |

Corrigé : CSP (form-action, base-uri), COEP, COOP, CORP, Permissions-Policy.

Exceptions acceptées (Informational) : Authentication Request Identified, Session Management Response Identified, directives de mise en cache. Ce sont des constats d'observation, sans impact de sécurité.
