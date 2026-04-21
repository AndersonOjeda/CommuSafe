from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from users.models import User


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            "id",
            "nombre_completo",
            "email",
            "rol",
            "is_active",
            "is_staff",
            "date_joined",
        )
        read_only_fields = fields


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, trim_whitespace=False)
    rol = serializers.ChoiceField(choices=User.Roles.choices, required=True)

    class Meta:
        model = User
        fields = (
            "id",
            "nombre_completo",
            "email",
            "password",
            "rol",
            "is_active",
            "is_staff",
            "date_joined",
        )
        read_only_fields = ("id", "is_active", "is_staff", "date_joined")

    def validate_nombre_completo(self, value):
        clean_value = value.strip()
        if not clean_value:
            raise serializers.ValidationError("El nombre_completo no puede estar vacio.")
        return clean_value

    def validate_email(self, value):
        clean_email = value.strip().lower()
        if not clean_email:
            raise serializers.ValidationError("El email es obligatorio.")
        if User.objects.filter(email__iexact=clean_email).exists():
            raise serializers.ValidationError("Ya existe un usuario con este email.")
        return clean_email

    def validate_password(self, value):
        validate_password(value)
        return value

    def create(self, validated_data):
        password = validated_data.pop("password")
        return User.objects.create_user(password=password, **validated_data)


class CommuSafeTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token["user_id"] = user.id
        token["email"] = user.email
        token["rol"] = user.rol
        return token

    def validate(self, attrs):
        data = super().validate(attrs)
        data["user"] = UserProfileSerializer(self.user).data
        return data
