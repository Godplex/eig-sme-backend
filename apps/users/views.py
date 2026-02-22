from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView

from .selectors import get_user_list
from .serializers import UserCreateInputSerializer, UserOutputSerializer
from .services import create_user


class LoginView(TokenObtainPairView):
    """
    POST /api/auth/login/
    Body: { "email": "...", "password": "..." }
    Retorna: { "access": "...", "refresh": "..." }
    """

    permission_classes = (AllowAny,)


class UserCreateView(APIView):
    """
    POST /api/users/create/
    Crea un nuevo usuario. No requiere autenticación.
    """

    permission_classes = (AllowAny,)

    def post(self, request: Request) -> Response:
        serializer = UserCreateInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = create_user(**serializer.validated_data)

        return Response(
            UserOutputSerializer(user).data,
            status=status.HTTP_201_CREATED,
        )


class UserListView(APIView):
    """
    GET /api/users/
    Lista todos los usuarios. Requiere autenticación JWT.
    """

    permission_classes = (IsAuthenticated,)

    def get(self, request: Request) -> Response:
        users = get_user_list()

        return Response(UserOutputSerializer(users, many=True).data)
