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

## Résultats des contrôles (état au 21/12/2026)

| Contrôle | Résultat observé | Suite donnée |
|---|---|---|
| OWASP ZAP (baseline) | Avant : High 0, Medium 1, Low 4, Info 5. Après : High 0, Medium 0, Low 0, Info 5 | En-têtes de sécurité corrigés (PR #16) |
| Hadolint | Avant : 1 remarque info (DL3066, USER non numérique). Après : aucune remarque (test local) | Corrigé (PR #17) |
| Checkov, Dockerfile | Avant : 47 réussis, 1 échec (CKV_DOCKER_2, HEALTHCHECK absent). Après : 48 réussis, 0 échec | Corrigé (PR #17) |
| Checkov, infra/ (Terraform) | 0 ressource évaluée : Checkov n'a pas de règle pour le fournisseur Terraform docker | Limite connue ; analyse du Dockerfile et envoi du rapport corrigés (PR #18) |
| Semgrep | 0 alerte (règles p/python et p/flask), 3 fichiers analysés dans app/ | Aucune action |
| Trivy image | 0 vulnérabilité HIGH/CRITICAL corrigible (Debian 13.8, paquets Python) | Aucune action |
| SBOM | CycloneDX 1.7, 2 787 composants | Conservé comme artifact du workflow Container |

Les 5 alertes ZAP restantes sont de niveau informatif (notamment détection du formulaire d'authentification et de la gestion de session).

## Limites identifiées

- Semgrep, Hadolint, Checkov et ZAP sont en mode alerte : ils ne bloquent pas la fusion.
- Le scan Trivy de l'image bloque son job, mais les checks Container ne font pas partie des checks requis de la branche main (requis : CI build-test, Gitleaks, Trivy dépendances).
- Le workflow Sign est indépendant du scan Trivy de l'image : une image peut être publiée et signée même si ce scan échoue.
- Trivy image est filtré sur HIGH et CRITICAL avec ignore-unfixed : « 0 » signifie aucune vulnérabilité corrigible de ces niveaux.
- Semgrep analyse uniquement le dossier app/.
- Checkov n'évalue aucune règle sur les ressources Terraform du fournisseur docker.
