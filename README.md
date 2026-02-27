# HealthPulse

Assistant de sante predictif avec integration IA Claude et donnees de wearables.

## Stack technique

### Backend
- **FastAPI** - Framework web asynchrone
- **PostgreSQL** - Base de donnees relationnelle
- **Redis** - Cache et broker de messages
- **Celery** - File de taches asynchrones
- **Claude AI (Anthropic)** - Analyse predictive de sante
- **SQLAlchemy** - ORM async
- **Alembic** - Migrations de base de donnees

### Frontend
- **React** - Bibliotheque UI
- **Vite** - Build tool
- **TypeScript** - Typage statique
- **Tailwind CSS** - Framework CSS utility-first
- **React Query (TanStack Query)** - Gestion du cache et des requetes serveur
- **React Router** - Routage SPA

## Ports

| Service   | Port  |
|-----------|-------|
| API       | 28000 |
| Adminer   | 28080 |
| Web       | 3000  |

## Endpoints API

Tous les endpoints sont prefixes par `/api/v1`.

### Authentication (`/api/v1/auth`)

| Methode | Endpoint           | Description                     |
|---------|--------------------|---------------------------------|
| POST    | `/auth/register`   | Inscription d'un nouvel utilisateur |
| POST    | `/auth/login`      | Connexion et obtention de tokens    |
| POST    | `/auth/refresh`    | Rafraichir le token d'acces         |
| GET     | `/auth/me`         | Obtenir le profil de l'utilisateur connecte |

### Users (`/api/v1/users`)

| Methode | Endpoint             | Description                          |
|---------|----------------------|--------------------------------------|
| GET     | `/users/profile`     | Obtenir le profil utilisateur        |
| PUT     | `/users/profile`     | Mettre a jour le profil              |
| POST    | `/users/onboarding`  | Completer l'onboarding utilisateur   |

### Health Data (`/api/v1/health`)

| Methode | Endpoint                   | Description                              |
|---------|----------------------------|------------------------------------------|
| GET     | `/health/sleep`            | Donnees de sommeil (parametres: start_date, end_date) |
| GET     | `/health/sleep/{date}`     | Donnees de sommeil pour une date         |
| GET     | `/health/stress`           | Donnees de stress                        |
| GET     | `/health/stress/{date}`    | Donnees de stress pour une date          |
| GET     | `/health/heart-rate`       | Donnees de frequence cardiaque           |
| GET     | `/health/heart-rate/{date}`| Donnees de frequence cardiaque pour une date |
| GET     | `/health/activity`         | Donnees d'activite physique              |
| GET     | `/health/activity/{date}`  | Donnees d'activite pour une date         |
| POST    | `/health/sync`             | Synchroniser les donnees depuis l'appareil connecte |

### Dashboard (`/api/v1/dashboard`)

| Methode | Endpoint              | Description                                   |
|---------|-----------------------|-----------------------------------------------|
| GET     | `/dashboard/summary`  | Resume du tableau de bord (parametres: period) |

### Predictions (`/api/v1/predictions`)

| Methode | Endpoint                             | Description                        |
|---------|--------------------------------------|------------------------------------|
| GET     | `/predictions`                       | Lister les predictions             |
| GET     | `/predictions/latest`                | Derniere prediction                |
| GET     | `/predictions/{id}`                  | Detail d'une prediction            |
| POST    | `/predictions/{id}/acknowledge`      | Accuser reception d'une prediction |
| POST    | `/predictions/analyze-now`           | Lancer une analyse a la demande    |

### Recommendations (`/api/v1/recommendations`)

| Methode | Endpoint                              | Description                              |
|---------|---------------------------------------|------------------------------------------|
| GET     | `/recommendations`                    | Lister les recommandations (filtre par statut) |
| GET     | `/recommendations/history`            | Historique des recommandations            |
| GET     | `/recommendations/{id}`               | Detail d'une recommandation              |
| PUT     | `/recommendations/{id}/status`        | Mettre a jour le statut                  |
| POST    | `/recommendations/{id}/track`         | Logger le suivi d'adherence              |
| PUT     | `/recommendations/{id}/feedback`      | Soumettre un feedback                    |

### Notifications (`/api/v1/notifications`)

| Methode | Endpoint                         | Description                           |
|---------|----------------------------------|---------------------------------------|
| GET     | `/notifications`                 | Lister les notifications              |
| GET     | `/notifications/unread-count`    | Nombre de notifications non lues      |
| PUT     | `/notifications/{id}/read`       | Marquer comme lue                     |
| PUT     | `/notifications/read-all`        | Marquer toutes comme lues             |
| GET     | `/notifications/preferences`     | Obtenir les preferences               |
| PUT     | `/notifications/preferences`     | Mettre a jour les preferences         |

## Mode Mock Terra API

Par defaut, l'application utilise un fournisseur de donnees mock pour la Terra API (wearables).
Ce comportement est controle par la variable d'environnement `TERRA_USE_MOCK=True` dans la configuration.

En mode mock, l'endpoint `/health/sync` genere des donnees de sante synthetiques realistes
pour le developpement et les tests, sans necessiter de connexion a un appareil reel.

Pour utiliser la vraie API Terra, configurez les variables suivantes dans votre `.env` :

```
TERRA_USE_MOCK=False
TERRA_API_KEY=your_api_key
TERRA_DEV_ID=your_dev_id
TERRA_WEBHOOK_SECRET=your_webhook_secret
```

## Tests

Les tests backend utilisent `pytest` avec `pytest-asyncio` et une base SQLite en memoire.

```bash
cd backend
pip install -r requirements.txt
pytest
```

## Demarrage rapide

### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 28000 --reload
```

### Frontend
```bash
cd apps/web
npm install
npm run dev
```
