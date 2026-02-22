from django.contrib.auth import get_user_model

User = get_user_model()


def create_user(
    *,
    username: str,
    email: str,
    password: str,
    first_name: str = "",
    last_name: str = "",
) -> User:
    """
    Crea y retorna un nuevo usuario activo.
    Toda la lógica de creación de usuarios vive aquí.
    """
    return User.objects.create_user(
        username=username,
        email=email,
        password=password,
        first_name=first_name,
        last_name=last_name,
    )
