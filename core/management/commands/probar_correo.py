"""python manage.py probar_correo [destino@correo.com]
Diagnostica por qué no salen los correos y manda uno de prueba sincrónico."""
import smtplib
import ssl
from django.conf import settings
from django.core.mail import send_mail
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Diagnostica el envío de correo (SMTP Gmail) y envía un correo de prueba.'

    def add_arguments(self, parser):
        parser.add_argument('destino', nargs='?', help='Correo al que enviar la prueba')

    def handle(self, *args, **o):
        w = self.stdout.write
        user = settings.EMAIL_HOST_USER
        pwd = settings.EMAIL_HOST_PASSWORD
        w(f'Backend activo : {settings.EMAIL_BACKEND}')
        w(f'Usuario (.env) : {user or "(VACÍO)"}')
        w(f'Contraseña     : {"(VACÍA)" if not pwd else str(len(pwd)) + " caracteres"}')
        if getattr(settings, 'EMAIL_SIN_CREDENCIALES', False):
            self.stdout.write(self.style.ERROR(
                '\n✖ El .env no tiene EMAIL_HOST_USER / EMAIL_HOST_PASSWORD reales.\n'
                '  Por eso ningún correo sale: ahora se imprimen en la terminal del servidor.\n'
                '  Arreglo: abre .env y pon\n'
                '     EMAIL_HOST_USER=tu_cuenta@gmail.com\n'
                '     EMAIL_HOST_PASSWORD=abcdefghijklmnop   (contraseña de aplicación, 16 letras)\n'
                '  Se crea en https://myaccount.google.com/apppasswords (requiere verificación en 2 pasos).'))
            return
        if len(pwd) != 16:
            self.stdout.write(self.style.WARNING(
                f'⚠ Una contraseña de aplicación de Google tiene 16 caracteres; la tuya tiene {len(pwd)}. '
                'Probablemente es tu contraseña normal o se copió mal.'))
        ok = False
        for puerto, modo in ((587, 'STARTTLS'), (465, 'SSL')):
            try:
                if modo == 'SSL':
                    s = smtplib.SMTP_SSL(settings.EMAIL_HOST, puerto, timeout=15,
                                         context=ssl.create_default_context())
                else:
                    s = smtplib.SMTP(settings.EMAIL_HOST, puerto, timeout=15)
                    s.starttls(context=ssl.create_default_context())
                s.login(user, pwd)
                s.quit()
                self.stdout.write(self.style.SUCCESS(f'✔ Puerto {puerto} ({modo}): conexión y login correctos'))
                ok = True
                break
            except smtplib.SMTPAuthenticationError as e:
                self.stdout.write(self.style.ERROR(
                    f'✖ Puerto {puerto}: Gmail rechazó la contraseña ({e.smtp_code}). '
                    'Crea una contraseña de aplicación nueva y cópiala sin espacios.'))
                break
            except Exception as e:
                self.stdout.write(self.style.WARNING(f'✖ Puerto {puerto} ({modo}): {type(e).__name__}: {e}'))
        if not ok:
            self.stdout.write('No se pudo iniciar sesión. Si fue por conexión, prueba otra red '
                              '(algunas redes bloquean SMTP). Si el puerto 465 funciona y el 587 no, avísame.')
            return
        destino = o.get('destino') or user
        try:
            send_mail('Prueba Chambazo SV', 'Si lees esto, el correo funciona.',
                      settings.DEFAULT_FROM_EMAIL, [destino], fail_silently=False)
            self.stdout.write(self.style.SUCCESS(f'✔ Correo de prueba enviado a {destino}. Revisa también Spam.'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'✖ Falló el envío: {e}'))
