from django.contrib.auth import get_user_model
from django.db.models import QuerySet

User = get_user_model()


def get_user_list() -> QuerySet:
    """
    Retorna todos los usuarios ordenados por fecha de registro descendente.
    Punto central para consultas de usuarios — extender aquí si se necesitan
    filtros, anotaciones o joins futuros.
    """
    return User.objects.all().order_by("-date_joined")
