from django.db import migrations, models

import users.managers


def normalize_existing_users(apps, schema_editor):
    user_model = apps.get_model("users", "User")
    role_map = {
        "resident": "residente",
        "security": "vigilancia",
        "admin": "administrador",
    }
    for user in user_model.objects.all():
        first_name = getattr(user, "first_name", "") or ""
        last_name = getattr(user, "last_name", "") or ""
        full_name = f"{first_name} {last_name}".strip()
        if not full_name:
            full_name = (user.email or "").split("@")[0] or "Usuario CommuSafe"
        user.nombre_completo = full_name
        user.rol = role_map.get(user.rol, user.rol)
        user.save(update_fields=["nombre_completo", "rol"])


class Migration(migrations.Migration):
    dependencies = [
        ("users", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="user",
            name="nombre_completo",
            field=models.CharField(default="", max_length=255),
            preserve_default=False,
        ),
        migrations.RenameField(
            model_name="user",
            old_name="role",
            new_name="rol",
        ),
        migrations.AlterField(
            model_name="user",
            name="rol",
            field=models.CharField(
                choices=[
                    ("residente", "Residente"),
                    ("administrador", "Administrador"),
                    ("vigilancia", "Vigilancia"),
                ],
                max_length=20,
            ),
        ),
        migrations.RunPython(normalize_existing_users, migrations.RunPython.noop),
        migrations.RemoveField(
            model_name="user",
            name="username",
        ),
        migrations.RemoveField(
            model_name="user",
            name="first_name",
        ),
        migrations.RemoveField(
            model_name="user",
            name="last_name",
        ),
        migrations.RemoveField(
            model_name="user",
            name="phone",
        ),
        migrations.RemoveField(
            model_name="user",
            name="apartment",
        ),
        migrations.RemoveField(
            model_name="user",
            name="created_at",
        ),
        migrations.RemoveField(
            model_name="user",
            name="updated_at",
        ),
        migrations.AlterModelManagers(
            name="user",
            managers=[
                ("objects", users.managers.UserManager()),
            ],
        ),
    ]
