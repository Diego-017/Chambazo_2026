from django.core.management.base import BaseCommand
from core.respaldo import crear_respaldo


class Command(BaseCommand):
    help = 'Crea una copia de seguridad de la base de datos en la carpeta backups/ (conserva las últimas 14).'

    def add_arguments(self, parser):
        parser.add_argument('--conservar', type=int, default=14)

    def handle(self, *args, **o):
        ruta = crear_respaldo(o['conservar'])
        self.stdout.write(self.style.SUCCESS(f'Respaldo creado: {ruta}'))
