#!/bin/bash
set -e

echo "⏳ Attente de la base de données..."
python << END
import sys
import time
import psycopg2
import os
from urllib.parse import urlparse

url = urlparse(os.environ.get('DATABASE_URL'))
for i in range(30):
    try:
        conn = psycopg2.connect(
            dbname=url.path[1:],
            user=url.username,
            password=url.password,
            host=url.hostname,
            port=url.port or 5432
        )
        conn.close()
        print("✅ Base de données prête !")
        break
    except psycopg2.OperationalError:
        print(f"⏳ Tentative {i+1}/30...")
        time.sleep(2)
else:
    print("❌ Impossible de se connecter à la base de données.")
    sys.exit(1)
END

echo "🔄 Application des migrations..."
python manage.py migrate --noinput

echo "📦 Collecte des fichiers statiques..."
python manage.py collectstatic --noinput --clear

echo "🌱 Chargement des données de test..."
python manage.py loaddata fixtures/initial_data.json || echo "⚠️  Fixtures déjà chargées ou inexistantes."

echo "👤 Création du superutilisateur admin (si inexistant)..."
python manage.py shell << 'PYEOF'
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser(
        username='admin',
        email='admin@kaydara.sn',
        password='admin1234',
        first_name='Administrateur',
        last_name='Kaydara'
    )
    print("✅ Superutilisateur 'admin' créé (mot de passe: admin1234)")
else:
    print("ℹ️  Superutilisateur 'admin' existe déjà.")
PYEOF

echo "🚀 Démarrage du serveur Django..."
exec python manage.py runserver 0.0.0.0:8000
