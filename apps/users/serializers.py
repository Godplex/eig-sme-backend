from django.contrib.auth import get_user_model
from rest_framework import serializers

User = get_user_model()


class UserCreateInputSerializer(serializers.Serializer):
    """Valida los datos de entrada para crear un usuario."""

    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=8)
    first_name = serializers.CharField(max_length=150, required=False, default="")
    last_name = serializers.CharField(max_length=150, required=False, default="")


class UserOutputSerializer(serializers.ModelSerializer):
    """Representa los datos de un usuario en la respuesta."""

    class Meta:
        model = User
        fields = ("id", "username", "email", "first_name", "last_name", "is_active", "date_joined")
