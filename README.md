# 🌿 Ferme École Agro-écologique de Kaydara
### Plateforme web complète — Django + PostgreSQL + Docker

> *« Retrouvons notre terre, elle nous nourrira… »*
> 
> Kaydara, commune de Fimela, Sine Saloum — Réserve UNESCO, Sénégal

---

## 🚀 Démarrage rapide (3 commandes)

```bash
git clone <votre-repo> kaydara
cd kaydara
docker-compose up --build
```

Ouvrez ensuite **http://localhost** dans votre navigateur.

---

## 🔑 Accès

| Rôle | URL | Login | Mot de passe |
|------|-----|-------|--------------|
| Site principal | http://localhost | — | — |
| Admin Django | http://localhost/admin | `admin` | `admin1234` |
| Boutique | http://localhost/boutique | — | — |
| Formations | http://localhost/formations | — | — |
| Tourisme | http://localhost/tourisme | — | — |
| Traçabilité QR | http://localhost/tracabilite | — | — |

---

## 📦 Stack Technique

| Couche | Technologie |
|--------|-------------|
| Backend | Django 4.2 |
| Base de données | PostgreSQL 15 |
| Frontend | Bootstrap 5 + Google Fonts + LottieFiles |
| QR Codes | Python `qrcode` library |
| Serveur WSGI | Gunicorn |
| Proxy | Nginx |
| Conteneurisation | Docker + docker-compose |

---

## 🏗️ Architecture du projet

```
kaydara/
├── apps/
│   ├── core/          🌿 Site vitrine (accueil, équipe, actualités)
│   ├── boutique/      🛒 E-commerce (produits, panier, commandes)
│   ├── formations/    🎓 Formations & inscriptions
│   ├── tourisme/      🌍 Agro-tourisme & réservations
│   ├── tracabilite/   📱 QR Code & traçabilité produits
│   └── users/         👤 Authentification & dashboard
├── kaydara/           ⚙️  Configuration Django (settings, urls)
├── templates/         🎨 Templates HTML par app
├── static/css/        💅 CSS custom (kaydara.css)
├── fixtures/          🌱 Données de démonstration
├── scripts/           🐳 Script de démarrage Docker
├── Dockerfile
├── docker-compose.yml
├── nginx.conf
└── requirements.txt
```

---

## 🌐 Modules du site

### 1. 🌿 Site Vitrine
- Accueil avec hero section, statistiques, témoignages
- Page À propos (histoire, équipe de 10 membres)
- Activités de la ferme (agriculture, élevage, mécanique, eau)
- Impact environnemental et social
- Contact

### 2. 🛒 Boutique E-commerce
- Catalogue filtrable par catégorie et recherche
- Fiches produits détaillées (bio, origine, stock)
- Panier (sessions + utilisateur connecté)
- Checkout avec choix du mode de paiement (Wave, Orange Money, Espèces)
- Confirmation de commande avec animation Lottie
- Historique des commandes

### 3. 🎓 Formations & Stages
- Formations longues (9 mois, internat inclus)
- Stages courts (8–10 jours, thèmes spécifiques)
- Inscription en ligne avec lettre de motivation
- Suivi du statut d'inscription
- Galerie des promotions depuis 2006

### 4. 🌍 Agro-Tourisme
- 4 types de visites (guidée, culturelle, UNESCO, séjour)
- Réservation en ligne avec calcul automatique du tarif
- Informations pratiques (accès, hébergement, saisons)
- Gestion des réservations utilisateur

### 5. 📱 Traçabilité QR Code
- Génération automatique de QR Code à la création d'un lot
- Page de fiche publique accessible via scan
- Informations : parcelle, producteur, méthode, date
- 3 parcelles et 3 producteurs de démonstration

### 6. 👤 Authentification
- Inscription / Connexion / Déconnexion
- Rôles : Admin et Client
- Dashboard personnel (commandes, formations, réservations)
- Gestion du profil (photo, téléphone, adresse)

---

## 🗄️ Données de démonstration

Au démarrage, les données suivantes sont automatiquement chargées :

| Données | Quantité |
|---------|----------|
| Membres de l'équipe | 10 (Gora Ndiaye, formateurs…) |
| Actualités | 3 |
| Témoignages | 3 |
| Produits boutique | 8 (manioc, mil, noix de coco…) |
| Catégories produits | 4 |
| Formations | 4 (1 longue + 3 stages) |
| Promotions historiques | 4 |
| Visites touristiques | 4 |
| Infos touristiques | 4 |
| Parcelles agricoles | 3 (Kaydara 1, 2, 3) |
| Producteurs | 3 |
| Statistiques ferme | 3 |

---

## 🐳 Commandes Docker utiles

```bash
# Démarrer le projet
docker-compose up --build

# Démarrer en arrière-plan
docker-compose up -d --build

# Voir les logs
docker-compose logs -f web

# Arrêter
docker-compose down

# Arrêter et supprimer les volumes (reset complet)
docker-compose down -v

# Accéder au shell Django
docker-compose exec web python manage.py shell

# Créer un superutilisateur supplémentaire
docker-compose exec web python manage.py createsuperuser

# Charger les fixtures manuellement
docker-compose exec web python manage.py loaddata fixtures/initial_data.json

# Générer un QR code manuellement (shell Django)
docker-compose exec web python manage.py shell -c "
from tracabilite.models import LotProduit
import datetime
lot = LotProduit.objects.create(
    nom_produit='Test Mangue Bio',
    methode_production='bio',
    date_production=datetime.date.today()
)
print('QR Code URL:', lot.get_url_tracabilite())
"
```

---

## 🔧 Variables d'environnement

Modifiez `docker-compose.yml` pour personnaliser :

```yaml
environment:
  DEBUG: "False"              # Passer à False en production
  SECRET_KEY: "votre-clé"    # Changer absolument en production
  DB_NAME: kaydara_db
  DB_USER: kaydara_user
  DB_PASSWORD: kaydara_pass  # Changer en production
  ALLOWED_HOSTS: "votre-domaine.sn,www.votre-domaine.sn"
```

---

## 🛠️ Développement local (sans Docker)

```bash
# Créer l'environnement virtuel
python -m venv venv
source venv/bin/activate   # Linux/Mac
# ou venv\Scripts\activate  # Windows

# Installer les dépendances
pip install -r requirements.txt

# Configurer le .env
cp .env .env.local
# Éditer .env.local avec vos paramètres PostgreSQL

# Migrations et démarrage
python manage.py migrate
python manage.py loaddata fixtures/initial_data.json
python manage.py createsuperuser
python manage.py runserver
```

---

## 📱 Test du QR Code

1. Ouvrir http://localhost/tracabilite/
2. Cliquer sur un lot → **Voir la fiche complète**
3. Ou depuis l'admin → **Traçabilité → Lots de produits** → créer un lot
4. Le QR code est généré automatiquement
5. Scanner avec n'importe quelle app de scan → redirige vers la fiche

---

## 🌍 Intégration Paiement (Wave & Orange Money)

Le paiement est actuellement **simulé**. Pour intégrer Wave ou Orange Money :

1. Obtenir les credentials API Wave (https://wave.com/api) ou Orange Money
2. Créer `apps/boutique/payment_backends.py`
3. Mettre à jour `checkout_view` dans `boutique/views.py`
4. Ajouter les clés API dans `docker-compose.yml` (variables d'env)

---

## 🏆 À propos de Kaydara

Créée en 2006 par **Gora Ndiaye** et l'association **Jardins d'Afrique**, la Ferme École
de Kaydara est située à Keur Samba Dia, dans la commune de Fimela (Fatick, Sénégal).

Elle forme les jeunes paysans aux pratiques agro-écologiques pour :
- Lutter contre l'exode rural
- Préserver les terres face à la salinisation
- Promouvoir l'agriculture biologique
- Développer l'entrepreneuriat rural

🔗 https://www.jardinsafrique.org
