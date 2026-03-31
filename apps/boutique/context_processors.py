"""
Context processor pour afficher le nombre d'articles dans le panier
sur toutes les pages du site.
"""


def cart_count(request):
    """Injecte le nombre d'articles du panier dans tous les templates."""
    count = 0
    try:
        from .models import Panier
        if request.user.is_authenticated:
            panier = Panier.objects.filter(client=request.user).first()
        else:
            session_key = request.session.session_key
            if not session_key:
                return {'cart_count': 0}
            panier = Panier.objects.filter(session_key=session_key, client=None).first()
        if panier:
            count = panier.nombre_articles()
    except Exception:
        # Silencieux pendant les migrations ou si la table n'existe pas encore
        pass
    return {'cart_count': count}
