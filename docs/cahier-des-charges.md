# Cahier des charges : SecureTask

## Contexte et problématique
Comment concevoir une chaîne CI/CD qui détecte les vulnérabilités, bloque les livraisons non conformes et se protège elle-même, sans ralentir les développeurs ?

## Objectifs
Application de démonstration, pipeline avec contrôles de secrets, SAST, SCA, conteneurs, IaC et DAST, quality gates, sécurisation de la chaîne, mesures.

## Besoins fonctionnels
Inscription, connexion, gestion des tâches par utilisateur, isolation des données.

## Besoins non fonctionnels
Mots de passe hachés, CSRF, en-têtes de sécurité, pipeline rapide, preuves conservées.

## Architecture
Flask + SQLite dans Docker ; GitHub Actions ; ghcr.io ; Cosign ; Terraform (provider Docker).

## Planning
Phases 0 à 6 du sujet.

## À compléter : état de l'art
DevOps vs DevSecOps, shift left, SAST/SCA/DAST, SBOM, SLSA, attaques de chaîne d'approvisionnement (SolarWinds, Codecov, Log4Shell).
