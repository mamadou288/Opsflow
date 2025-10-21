# OpsFlow – API de gestion des incidents

**OpsFlow** est une API backend développée avec **Django REST Framework** et **PostgreSQL**.  
Elle permet de **créer, suivre et gérer les incidents** au sein d’une organisation,  
avec un système d’**escalade automatique**, de **journalisation des actions (audit)**  
et de **permissions basées sur les rôles** (Reporter, Engineer, Manager).

---

## Stack technique
- **Django + Django REST Framework**
- **PostgreSQL**
- **Redis**
- **Docker Compose**
- **Authentification JWT**

---
## Structure du projet
opsflow/
├── config/              # Configuration principale Django
├── core/                # Modèles abstraits, utils, rôle & permissions
├── user/                # Utilisateurs, rôles, permissions
├── incident/            # Gestion des incidents et commentaires
├── escalation/          # Politique d’escalade et détection des incidents en retard
├── audit/               # Journalisation automatique (AuditLog)
├── docker-compose.yml
├── Dockerfile
└── README.md

---
## Fonctionnalités principales
- Gestion des utilisateurs et rôles (Reporter / Engineer / Manager)  
- Authentification JWT (bientôt)  
- Création et suivi des incidents  
- Commentaires et pièces jointes sur les incidents  
- Escalade automatique des incidents non résolus  
- Historique complet des actions via l’audit trail  
- Architecture modulaire : `core`, `user`, `incident`, `escalation`, `audit`

---

## Installation et lancement (Docker)

### Cloner le projet
- git clone https://github.com/<ton_username>/OpsFlow.git
- cd OpsFlow

### Copier le fichier d’environnement
- cp .env.example .env
- docker-compose up --build

### Lancer les services
- docker-compose up --build

### Accéder à l’application
- API locale : http://localhost:8000
- PostgreSQL : port 5432
- Redis : port 6379