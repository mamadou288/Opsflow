import threading

_user_storage = threading.local()

class RequestUserMiddleware:
    """
    Stocke l'utilisateur courant dans un thread local pour y accéder
    hors des vues (ex: signaux, services).
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        _user_storage.user = getattr(request, "user", None)
        response = self.get_response(request)
        _user_storage.user = None
        return response

def get_current_user():
    """Retourne l'utilisateur courant stocké dans le thread local."""
    return getattr(_user_storage, "user", None)
