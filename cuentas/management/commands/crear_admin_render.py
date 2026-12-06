import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = "Crea o actualiza el administrador de Cacao Gestión en producción."

    def handle(self, *args, **options):
        User = get_user_model()

        username = "admin_cacao"
        password = os.environ.get("RENDER_ADMIN_PASSWORD")

        if not password:
            raise CommandError(
                "Falta configurar la variable RENDER_ADMIN_PASSWORD."
            )

        user, created = User.objects.get_or_create(
            username=username,
            defaults={
                "is_staff": True,
                "is_superuser": True,
                "is_active": True,
            },
        )

        user.is_staff = True
        user.is_superuser = True
        user.is_active = True
        user.set_password(password)
        user.save()

        if created:
            self.stdout.write(
                self.style.SUCCESS(
                    "Administrador admin_cacao creado correctamente."
                )
            )
        else:
            self.stdout.write(
                self.style.SUCCESS(
                    "Administrador admin_cacao actualizado correctamente."
                )
            )