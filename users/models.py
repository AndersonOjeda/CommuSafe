from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models
from django.utils import timezone

from users.managers import UserManager


class CommuSafeUserManager(UserManager):
    """
    Alias para compatibilidad con la migracion inicial users.0001_initial.
    """

    pass


class User(AbstractBaseUser, PermissionsMixin):
    class Roles(models.TextChoices):
        RESIDENTE = "residente", "Residente"
        ADMINISTRADOR = "administrador", "Administrador"
        VIGILANCIA = "vigilancia", "Vigilancia"

    email = models.EmailField(unique=True)
    nombre_completo = models.CharField(max_length=255)
    rol = models.CharField(max_length=20, choices=Roles.choices)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(default=timezone.now)

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["nombre_completo", "rol"]

    # Alias para mantener compatibilidad de codigo legado interno.
    Role = Roles

    def __str__(self):
        return f"{self.email} ({self.rol})"
