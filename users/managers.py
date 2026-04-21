from django.contrib.auth.base_user import BaseUserManager


class UserManager(BaseUserManager):
    use_in_migrations = True

    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("El email es obligatorio.")
        if not password:
            raise ValueError("La contrasena es obligatoria.")
        if not extra_fields.get("nombre_completo"):
            raise ValueError("El nombre_completo es obligatorio.")
        if not extra_fields.get("rol"):
            raise ValueError("El rol es obligatorio.")

        email = self.normalize_email(email).lower()
        extra_fields.setdefault(
            "is_staff",
            extra_fields.get("rol") == self.model.Roles.ADMINISTRADOR,
        )
        extra_fields.setdefault("is_active", True)

        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("nombre_completo", "Administrador del sistema")
        extra_fields.setdefault("rol", self.model.Roles.ADMINISTRADOR)
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("El superusuario debe tener is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("El superusuario debe tener is_superuser=True.")
        if extra_fields.get("rol") != self.model.Roles.ADMINISTRADOR:
            raise ValueError("El superusuario debe tener rol='administrador'.")

        return self.create_user(email, password, **extra_fields)
