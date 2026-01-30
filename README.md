# Rapport de travail que j'ai accompli pour la session normale de Developpemnt Web

# API de Booking pour Espaces de Co-working 

Une API REST complète pour gérer les réservations d'espaces de co-working, construite avec **Django 4.2** et **Django REST Framework**.

## Fonctionnalités

✅ **Authentification JWT** - Sécurisation des endpoints avec tokens JWT  
✅ **Gestion des espaces** - CRUD complet pour les espaces de travail  
✅ **Gestion des réservations** - Création, modification, annulation de réservations  
✅ **Validation intelligente** - Vérification des chevauchements de réservations  
✅ **Tarification automatique** - Calcul automatique des prix en fonction de la durée  
✅ **Documentation API** - Swagger/Redoc intégré  
✅ **Gestion des paiements** - Structure pour intégration des paiements  

## Structure du Projet

```
NJEMBE MATHIEU_SN_Webdev_P2/
├── .venv/                    # Environnement virtuel
├── config/                   # Configuration Django
│   ├── settings.py          # Paramètres du projet
│   ├── urls.py              # URLs principales
│   └── wsgi.py
├── coworking/               # Application principale
│   ├── models.py            # Modèles (User, Workspace, Booking, Payment)
│   ├── views.py             # ViewSets API
│   ├── serializers.py       # Sérialiseurs DRF
│   ├── urls.py              # URLs de l'app
│   └── migrations/          # Migrations base de données
├── manage.py                # Gestion Django
├── .env                     # Variables d'environnement
├── db.sqlite3               # Base de données SQLite
├── populate_db.py           # Script de population des données
├── test_api.py              # Script de test API
└── requirements.txt         # Dépendances Python
```

## Installation

### 1. Prérequis
- Python 3.8+
- pip et virtualenv

### 2. Configuration de l'environnement

```powershell
# Sur Windows (PowerShell)
cd "C:\Users\njemb\Documents\master 2024\2025\NJEMBE MATHIEU_SN_Webdev_P2"

# Activer l'environnement virtuel
.\.venv\Scripts\Activate.ps1

# Installer les dépendances
pip install django==4.2.27 djangorestframework==3.14.0 djangorestframework-simplejwt==5.3.0 drf-yasg==1.21.7 python-decouple==3.8 django-cors-headers==4.3.1
```

### 3. Configuration initiale

```powershell
# Créer les migrations
python manage.py makemigrations coworking

# Appliquer les migrations
python manage.py migrate

# Créer un super-utilisateur
python manage.py createsuperuser

# Peupler la base de données avec des espaces d'exemple
python populate_db.py
```

## Utilisation

### Démarrer le serveur

```powershell
python manage.py runserver
```

Le serveur sera accessible à `http://localhost:8000`

### Accès aux interfaces

| URL | Description |
|-----|-------------|
| `http://localhost:8000/admin/` | Panel d'administration Django |
| `http://localhost:8000/swagger/` | Documentation API Swagger |
| `http://localhost:8000/redoc/` | Documentation API ReDoc |

## Authentification API

### Obtenir un token JWT

```bash
curl -X POST http://localhost:8000/api/auth/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "YOUR_PASSWORD"}'
```

Réponse:
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### Utiliser le token

Inclure le token dans l'en-tête `Authorization`:
```
Authorization: Bearer <access_token>
```

## Endpoints API

### Espaces de Co-working

```bash
# Lister tous les espaces
GET /api/workspaces/

# Créer un nouvel espace
POST /api/workspaces/
{
  "name": "Bureau privé",
  "description": "Description...",
  "workspace_type": "private_office",
  "capacity": 2,
  "price_per_hour": 50.00,
  "amenities": ["wifi", "climatisation"],
  "is_active": true
}

# Détails d'un espace
GET /api/workspaces/{id}/

# Modifier un espace
PATCH /api/workspaces/{id}/

# Supprimer un espace
DELETE /api/workspaces/{id}/
```

### Réservations

```bash
# Lister mes réservations
GET /api/bookings/

# Créer une réservation
POST /api/bookings/
{
  "workspace": "42912268-3386-42bf-abd4-2b1cf8a09fb7",
  "start_time": "2026-02-01T10:00:00",
  "end_time": "2026-02-01T12:00:00",
  "notes": "Important meeting room"
}

# Détails d'une réservation
GET /api/bookings/{id}/

# Modifier une réservation
PATCH /api/bookings/{id}/

# Annuler une réservation
DELETE /api/bookings/{id}/

# Mes réservations uniquement
GET /api/bookings/my_bookings/
```

## Modèles de Données

### User
- Étend le modèle Django User
- Rôles: `member`, `admin`
- Champs additionnels: `phone`, `company`

### Workspace
- `id`: UUID (clé primaire)
- `name`: Nom de l'espace
- `description`: Description
- `workspace_type`: Type (`private_office`, `shared_desk`, `meeting_room`, `event_space`)
- `capacity`: Capacité en personnes
- `price_per_hour`: Prix par heure
- `amenities`: Liste des équipements (JSON)
- `is_active`: Statut actif

### Booking
- `id`: UUID (clé primaire)
- `user`: Utilisateur (ForeignKey)
- `workspace`: Espace (ForeignKey)
- `start_time`: Date/heure de début
- `end_time`: Date/heure de fin
- `status`: (`pending`, `confirmed`, `cancelled`, `completed`)
- `total_price`: Prix calculé automatiquement
- `notes`: Notes optionnelles

### Payement
- `id`: UUID
- `booking`: Réservation (ForeignKey)
- `amount`: Montant
- `status`: (`pending`, `completed`, `failed`)
- `provider`: Fournisseur de paiement
- `transaction_id`: ID de transaction

## Validations

### Réservations
- La durée minimale est de **30 minutes**
- La durée maximale est de **8 heures**
- Les espaces ne peuvent pas être surréservés (vérification des chevauchements)
- Seuls les utilisateurs authentifiés peuvent créer des réservations

## Exécution des Tests

```powershell
# Copy paste l'output 
python test_api.py
```

Résultat attendu:
```
============================================================
TEST API - COWORKING BOOKING SYSTEM
============================================================

[1] GET /api/workspaces/
Status: 200
✓ Workspaces found: 3

[2] POST /api/bookings/ (Create booking)
Status: 201
✓ Booking created successfully

[3] GET /api/bookings/
Status: 200
✓ Bookings found: 1
```

## Configuration pour Production

### 1. Créer un fichier `.env`
```
#en fait j'ai vraiment laisse la cle comme ca
SECRET_KEY=votre-clé-secrète-sécurisée
DEBUG=False
ALLOWED_HOSTS=localhost,127.0.0.1,votre-domaine.com

```

### 2. Paramètres de sécurité

```python
# Dans settings.py pour production:
DEBUG = False
ALLOWED_HOSTS = ['votre-domaine.com']
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
```

### 3.J'ai du utiliser un bd postgress
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'coworking_db',
        'USER': 'postgres',
        'PASSWORD': 'password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## Dépôt des fichiers

Les fichiers que j'ai pu genererer et tester incluent:

### Fichiers créés
- ✅ [config/settings.py](config/settings.py) - Configuration Django complète
- ✅ [config/urls.py](config/urls.py) - Routage API avec JWT et Swagger
- ✅ [coworking/models.py](coworking/models.py) - Modèles (User, Workspace, Booking, Payment)
- ✅ [coworking/serializers.py](coworking/serializers.py) - Sérialiseurs DRF
- ✅ [coworking/views.py](coworking/views.py) - ViewSets API
- ✅ [coworking/urls.py](coworking/urls.py) - Routeur API
- ✅ [.env](.env) - Configuration d'environnement
- ✅ [populate_db.py](populate_db.py) - Script de population

### Scripts de test
- ✅ [test_api.py](test_api.py) - Tests API complets
- ✅ [debug_api.py](debug_api.py) - Debug API

### Migrations
- ✅ [coworking/migrations/0001_initial.py](coworking/migrations/0001_initial.py) - Création initiale


### Étapes complétées:
1. ✅ Configuration initiale avec virtualenv Python
2. ✅ Installation de toutes les dépendances Django/DRF
3. ✅ Structure du projet Django créée
4. ✅ Modèles de données implémentés
5. ✅ Sérialiseurs DRF configurés
6. ✅ ViewSets et endpoints API créés
7. ✅ Authentification JWT intégrée
8. ✅ Documentation Swagger/Redoc activée
9. ✅ Tests API exécutés avec succès
10. ✅ Base de données peuplée avec données d'exemple

### Fonctionnalités testées:
- ✅ GET /api/workspaces/ - Récupération des espaces
- ✅ POST /api/bookings/ - Création de réservations
- ✅ GET /api/bookings/ - Récupération des réservations
- ✅ Authentification JWT fonctionnelle
- ✅ Calcul automatique des prix
- ✅ Validation des réservations



## Support et Documentation

- 📖 Django: https://docs.djangoproject.com/
- 📖 Django REST Framework: https://www.django-rest-framework.org/
- 📖 Simple JWT: https://django-rest-framework-simplejwt.readthedocs.io/
- 📖 drf-yasg: https://drf-yasg.readthedocs.io/



**Créé par**: Njembe Mathieu  
**Date**: 30 Janvier 2026  
**Statut**: Complet et fonctionnel ✅
