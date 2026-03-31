#!/bin/bash
# ================================================
# Ferme Kaydara — Script de démarrage Docker
# ================================================
set -e

echo ""
echo "🌿 ============================================="
echo "🌿  Ferme École Agro-écologique de Kaydara"
echo "🌿  Démarrage de l'application..."
echo "🌿 ============================================="
echo ""

# ── Attente de PostgreSQL ──────────────────────────
echo "⏳ Attente de la base de données PostgreSQL..."
until python -c "
import psycopg2, os, sys
try:
    psycopg2.connect(
        dbname=os.environ.get('DB_NAME','kaydara_db'),
        user=os.environ.get('DB_USER','kaydara_user'),
        password=os.environ.get('DB_PASSWORD','kaydara_pass'),
        host=os.environ.get('DB_HOST','db'),
        port=int(os.environ.get('DB_PORT',5432))
    ).close()
    sys.exit(0)
except psycopg2.OperationalError:
    sys.exit(1)
" 2>/dev/null; do
    echo "   DB non disponible, nouvelle tentative dans 2s..."
    sleep 2
done
echo "✅ Base de données disponible !"
echo ""

cd /app

# ── Migrations ────────────────────────────────────
echo "🔄 Application des migrations..."
python manage.py makemigrations users     --noinput 2>/dev/null || true
python manage.py makemigrations core     --noinput 2>/dev/null || true
python manage.py makemigrations boutique --noinput 2>/dev/null || true
python manage.py makemigrations formations --noinput 2>/dev/null || true
python manage.py makemigrations tourisme  --noinput 2>/dev/null || true
python manage.py makemigrations tracabilite --noinput 2>/dev/null || true
python manage.py migrate --noinput
echo "✅ Migrations appliquées !"
echo ""

# ── Fichiers statiques ────────────────────────────
echo "📦 Collecte des fichiers statiques..."
python manage.py collectstatic --noinput --clear
echo "✅ Fichiers statiques collectés !"
echo ""

# ── Superutilisateur admin ────────────────────────
echo "👤 Création du superutilisateur admin (si inexistant)..."
python manage.py shell -c "
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser(
        username='admin',
        email='admin@kaydara.sn',
        password='admin1234',
        first_name='Administrateur',
        last_name='Kaydara',
        role='admin'
    )
    print('✅ Superutilisateur admin créé (mdp: admin1234)')
else:
    print('ℹ️  Superutilisateur admin existe déjà')
"
echo ""

# ── Données initiales ─────────────────────────────
echo "🌱 Chargement des données de démonstration..."
python manage.py loaddata fixtures/initial_data.json 2>/dev/null \
    && echo "✅ Données initiales chargées !" \
    || echo "ℹ️  Données initiales déjà présentes (ignorées)"
echo ""

# ── Démarrage Gunicorn ────────────────────────────
echo "🚀 ============================================="
echo "🚀  Site disponible sur : http://localhost"
echo "🚀  Admin Django       : http://localhost/admin"
echo "🚀  Login admin        : admin / admin1234"
echo "🚀 ============================================="
echo ""

exec gunicorn kaydara.wsgi:application \
    --bind 0.0.0.0:8000 \
    --workers 3 \
    --timeout 120 \
    --access-logfile - \
    --error-logfile - \
    --log-level info
