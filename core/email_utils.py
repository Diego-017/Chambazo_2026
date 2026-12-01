"""
email_utils.py — Chambazo SV
Funciones de envío de correo usando Gmail (chambazosv@gmail.com).
"""
import secrets
import threading
from django.core.mail import send_mail, EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings
from django.utils.html import strip_tags


def get_from_email():
    f = getattr(settings, 'DEFAULT_FROM_EMAIL', '') or 'Chambazo SV <chambazosv@gmail.com>'
    if '<>' in f or not f.strip():
        return 'Chambazo SV <chambazosv@gmail.com>'
    return f

FROM_EMAIL = get_from_email()


def generar_codigo_6():
    """Genera un código numérico de 6 dígitos."""
    return f"{secrets.randbelow(900000) + 100000}"


def enviar_codigo_verificacion(user, codigo):
    """Envía el código de 6 dígitos para verificar el correo al registrarse."""
    asunto = '✅ Tu código de verificación — Chambazo SV'
    html = f"""
    <div style="font-family:Arial,sans-serif;max-width:500px;margin:0 auto;background:#f8fafc;padding:32px;border-radius:16px;">
      <div style="text-align:center;margin-bottom:24px;">
        <h1 style="color:#064e3b;font-size:2rem;margin:0;">🔧 Chambazo</h1>
        <p style="color:#6b7280;margin:4px 0 0;">La plataforma de chambas de El Salvador</p>
      </div>
      <div style="background:#fff;border-radius:12px;padding:28px;border:1px solid #e2e8f0;">
        <h2 style="color:#0f172a;font-size:1.3rem;margin:0 0 12px;">Hola, {user.first_name or user.username} 👋</h2>
        <p style="color:#475569;line-height:1.6;">Para confirmar tu cuenta en Chambazo, ingresa el siguiente código en la plataforma:</p>
        <div style="text-align:center;margin:28px 0;">
          <div style="font-size:2.8rem;font-weight:900;letter-spacing:10px;color:#064e3b;
                      background:#ecfdf5;border:2px dashed #10b981;border-radius:12px;
                      padding:18px 28px;display:inline-block;">{codigo}</div>
        </div>
        <p style="color:#64748b;font-size:0.88rem;text-align:center;margin:0;">
          ⏱️ Este código expira en <strong>15 minutos</strong>.
        </p>
      </div>
      <p style="color:#94a3b8;font-size:0.8rem;text-align:center;margin-top:20px;">
        Si no creaste una cuenta en Chambazo, ignora este correo.
      </p>
    </div>
    """
    return _enviar_html(asunto, html, [user.email])


def enviar_codigo_2fa(user, codigo):
    """HU059: Envía código de autenticación de dos factores (2FA) con validez de 5 min."""
    asunto = '🔐 Código de Acceso 2FA — Chambazo SV'
    html = f"""
    <div style="font-family:Arial,sans-serif;max-width:500px;margin:0 auto;background:#f8fafc;padding:32px;border-radius:16px;">
      <div style="text-align:center;margin-bottom:24px;">
        <h1 style="color:#064e3b;font-size:2rem;margin:0;">🔧 Chambazo SV</h1>
        <p style="color:#6b7280;margin:4px 0 0;">Verificación de Seguridad en Dos Pasos</p>
      </div>
      <div style="background:#fff;border-radius:12px;padding:28px;border:1px solid #e2e8f0;">
        <h2 style="color:#0f172a;font-size:1.3rem;margin:0 0 12px;">Hola, {user.first_name or user.username} 🛡️</h2>
        <p style="color:#475569;line-height:1.6;">Se solicitó un inicio de sesión seguro con doble factor en tu cuenta de Chambazo. Tu código de verificación es:</p>
        <div style="text-align:center;margin:28px 0;">
          <div style="font-size:2.8rem;font-weight:900;letter-spacing:10px;color:#047857;
                      background:#ecfdf5;border:2px solid #059669;border-radius:12px;
                      padding:18px 28px;display:inline-block;">{codigo}</div>
        </div>
        <p style="color:#64748b;font-size:0.88rem;text-align:center;margin:0;">
          ⏱️ Este código es de un solo uso y expira en <strong>5 minutos</strong>.
        </p>
      </div>
      <p style="color:#94a3b8;font-size:0.8rem;text-align:center;margin-top:20px;">
        Si no intentaste iniciar sesión, cambia tu contraseña inmediatamente.
      </p>
    </div>
    """
    return _enviar_html(asunto, html, [user.email])


def enviar_notif_ticket_soporte(ticket):
    """HU052: Notifica al equipo de Chambazo SV y envía confirmación al usuario que contactó soporte."""
    correo_chambazo = getattr(settings, 'EMAIL_HOST_USER', '') or 'pointsgreen4@gmail.com'

    # 1. Correo interno que recibe el equipo Chambazo SV
    asunto_admin = f'🚨 [Ticket #{ticket.id}] {ticket.asunto} — Prioridad: {ticket.prioridad.upper()}'
    html_admin = f"""
    <div style="font-family:Arial,sans-serif;max-width:600px;margin:0 auto;background:#f8fafc;padding:32px;border-radius:16px;">
      <div style="text-align:center;margin-bottom:20px;">
        <h1 style="color:#064e3b;font-size:1.8rem;margin:0;">🔧 Chambazo SV — Soporte</h1>
        <p style="color:#6b7280;margin:4px 0 0;">Nueva solicitud de asistencia recibida</p>
      </div>
      <div style="background:#fff;border-radius:12px;padding:24px;border:1px solid #e2e8f0;margin-bottom:20px;">
        <div style="border-bottom:1px solid #f1f5f9;padding-bottom:12px;margin-bottom:14px;">
          <h2 style="color:#0f172a;font-size:1.1rem;margin:0 0 8px;">Ticket #{ticket.id}: {ticket.asunto}</h2>
          <span style="background:#ecfdf5;color:#047857;font-weight:700;padding:4px 10px;border-radius:20px;font-size:0.78rem;">
            PRIORIDAD: {ticket.prioridad.upper()}
          </span>
        </div>
        <p style="margin:6px 0;color:#334155;font-size:0.9rem;"><strong>Nombre:</strong> {ticket.nombre}</p>
        <p style="margin:6px 0;color:#334155;font-size:0.9rem;"><strong>Correo:</strong> <a href="mailto:{ticket.email}" style="color:#047857;">{ticket.email}</a></p>
        <p style="margin:6px 0;color:#334155;font-size:0.9rem;"><strong>Usuario en plataforma:</strong> {ticket.usuario.username if ticket.usuario else 'Sin cuenta / Visitante'}</p>
        <div style="margin-top:16px;background:#f1f5f9;border-left:4px solid #047857;padding:14px;border-radius:6px;">
          <strong style="color:#0f172a;display:block;margin-bottom:6px;">Mensaje del usuario:</strong>
          <p style="color:#334155;white-space:pre-wrap;line-height:1.6;margin:0;">{ticket.mensaje}</p>
        </div>
      </div>
      <p style="color:#94a3b8;font-size:0.78rem;text-align:center;">
        Responde directamente a: <a href="mailto:{ticket.email}" style="color:#047857;">{ticket.email}</a>
      </p>
    </div>
    """
    _enviar_html(asunto_admin, html_admin, [correo_chambazo])

    # 2. Confirmación al usuario que envió el ticket
    asunto_usuario = f'📨 Recibimos tu mensaje — Ticket #{ticket.id} | Chambazo SV'
    html_usuario = f"""
    <div style="font-family:Arial,sans-serif;max-width:540px;margin:0 auto;background:#f8fafc;padding:32px;border-radius:16px;">
      <div style="text-align:center;margin-bottom:24px;">
        <h1 style="color:#064e3b;font-size:2rem;margin:0;">🔧 Chambazo SV</h1>
        <p style="color:#6b7280;margin:4px 0 0;">Confirmación de recepción</p>
      </div>
      <div style="background:#fff;border-radius:12px;padding:24px;border:1px solid #e2e8f0;">
        <h2 style="color:#0f172a;font-size:1.2rem;margin:0 0 10px;">Hola, {ticket.nombre} 👋</h2>
        <p style="color:#475569;line-height:1.6;">
          Recibimos tu consulta sobre <strong>"{ticket.asunto}"</strong>. Nuestro equipo de soporte revisará tu caso y te responderá a la brevedad posible.
        </p>
        <div style="margin:18px 0;padding:12px 16px;background:#ecfdf5;border-radius:8px;border:1px solid #a7f3d0;text-align:center;">
          <p style="margin:0;color:#065f46;font-size:1rem;font-weight:700;">Número de Ticket: #{ticket.id}</p>
          <p style="margin:4px 0 0;color:#065f46;font-size:0.85rem;">Estado: Recibido — En revisión</p>
        </div>
        <p style="color:#64748b;font-size:0.85rem;margin:0;">
          Si tienes información adicional, responde directamente a este correo.
        </p>
      </div>
    </div>
    """
    return _enviar_html(asunto_usuario, html_usuario, [ticket.email])


def enviar_bienvenida(user):
    """Correo de bienvenida una vez verificada la cuenta."""
    asunto = '🎉 ¡Bienvenido a Chambazo SV!'
    html = f"""
    <div style="font-family:Arial,sans-serif;max-width:500px;margin:0 auto;background:#f8fafc;padding:32px;border-radius:16px;">
      <div style="text-align:center;margin-bottom:24px;">
        <h1 style="color:#064e3b;font-size:2rem;margin:0;">🔧 Chambazo</h1>
        <p style="color:#6b7280;margin:4px 0 0;">La plataforma de chambas de El Salvador</p>
      </div>
      <div style="background:#fff;border-radius:12px;padding:28px;border:1px solid #e2e8f0;">
        <h2 style="color:#0f172a;font-size:1.3rem;margin:0 0 12px;">¡Tu cuenta está activa, {user.first_name or user.username}! 🎊</h2>
        <p style="color:#475569;line-height:1.6;">Ya puedes empezar a usar Chambazo. ¡Encuentra oportunidades de trabajo confiables en El Salvador!</p>
        <div style="margin:24px 0;padding:16px;background:#ecfdf5;border-radius:8px;border-left:4px solid #10b981;">
          <p style="color:#065f46;margin:0;font-weight:600;">✅ Completa tu perfil para destacar entre los demás trabajadores.</p>
        </div>
        <div style="text-align:center;margin-top:24px;">
          <a href="http://chambazo.com" style="background:#064e3b;color:#fff;padding:12px 28px;border-radius:8px;text-decoration:none;font-weight:700;font-size:1rem;">Ir a mi Panel →</a>
        </div>
      </div>
      <p style="color:#94a3b8;font-size:0.8rem;text-align:center;margin-top:20px;">
        Chambazo SV · chambazosv@gmail.com
      </p>
    </div>
    """
    return _enviar_html(asunto, html, [user.email])


def enviar_reset_password(user, token, request=None):
    """Envía el enlace para recuperar contraseña."""
    from django.urls import reverse
    link = f"http://127.0.0.1:8000/reset-password/{token}/"
    if request:
        link = request.build_absolute_uri(reverse('reset_password', args=[token]))

    asunto = '🔑 Recupera tu contraseña — Chambazo SV'
    html = f"""
    <div style="font-family:Arial,sans-serif;max-width:500px;margin:0 auto;background:#f8fafc;padding:32px;border-radius:16px;">
      <div style="text-align:center;margin-bottom:24px;">
        <h1 style="color:#064e3b;font-size:2rem;margin:0;">🔧 Chambazo</h1>
        <p style="color:#6b7280;margin:4px 0 0;">La plataforma de chambas de El Salvador</p>
      </div>
      <div style="background:#fff;border-radius:12px;padding:28px;border:1px solid #e2e8f0;">
        <h2 style="color:#0f172a;font-size:1.3rem;margin:0 0 12px;">Hola, {user.first_name or user.username} 👋</h2>
        <p style="color:#475569;line-height:1.6;">Recibimos una solicitud para restablecer la contraseña de tu cuenta.</p>
        <p style="color:#475569;line-height:1.6;">Haz clic en el botón de abajo para crear una nueva contraseña:</p>
        <div style="text-align:center;margin:28px 0;">
          <a href="{link}" style="background:#064e3b;color:#fff;padding:14px 32px;border-radius:8px;
                                   text-decoration:none;font-weight:700;font-size:1rem;display:inline-block;">
            🔑 Restablecer Contraseña
          </a>
        </div>
        <p style="color:#64748b;font-size:0.88rem;text-align:center;margin:0;">
          ⏱️ Este enlace expira en <strong>2 horas</strong>.
        </p>
        <div style="margin-top:20px;padding:12px;background:#fff7ed;border-radius:8px;border-left:4px solid #f59e0b;">
          <p style="color:#92400e;margin:0;font-size:0.85rem;">⚠️ Si no solicitaste este cambio, ignora este correo. Tu contraseña no cambiará.</p>
        </div>
      </div>
    </div>
    """
    return _enviar_html(asunto, html, [user.email])


def enviar_notif_nueva_solicitud(contratista, solicitud):
    """Notifica al contratista que un trabajador aplicó a su trabajo."""
    t = solicitud.trabajo
    w = solicitud.trabajador
    asunto = f'📩 Nueva solicitud para: {t.titulo}'
    html = f"""
    <div style="font-family:Arial,sans-serif;max-width:500px;margin:0 auto;background:#f8fafc;padding:32px;border-radius:16px;">
      <div style="text-align:center;margin-bottom:24px;">
        <h1 style="color:#064e3b;font-size:2rem;margin:0;">🔧 Chambazo</h1>
      </div>
      <div style="background:#fff;border-radius:12px;padding:28px;border:1px solid #e2e8f0;">
        <h2 style="color:#0f172a;font-size:1.2rem;margin:0 0 16px;">¡Tienes una nueva solicitud!</h2>
        <p style="color:#475569;"><strong>{w.get_full_name() or w.username}</strong> aplicó a tu oferta:</p>
        <div style="background:#f0fdf4;border-radius:8px;padding:14px;margin:16px 0;border-left:4px solid #10b981;">
          <p style="margin:0;color:#065f46;font-weight:700;font-size:1.05rem;">{t.titulo}</p>
          <p style="margin:4px 0 0;color:#475569;font-size:0.9rem;">📍 {t.ubicacion} · 💵 ${t.presupuesto}</p>
        </div>
        <div style="text-align:center;margin-top:20px;">
          <a href="http://127.0.0.1:8000/panel-contratista/" style="background:#064e3b;color:#fff;padding:12px 28px;border-radius:8px;text-decoration:none;font-weight:700;">Ver solicitud →</a>
        </div>
      </div>
    </div>
    """
    _enviar_html(asunto, html, [contratista.email])


def enviar_notif_estado_solicitud(trabajador, solicitud):
    """Notifica al trabajador el cambio de estado de su solicitud."""
    t = solicitud.trabajo
    estado_labels = {
        'aceptado': ('✅ ¡Solicitud aceptada!', '#065f46', '#ecfdf5'),
        'rechazado': ('❌ Solicitud rechazada', '#991b1b', '#fef2f2'),
        'contratado': ('🏆 ¡Felicidades! Fuiste contratado', '#065f46', '#ecfdf5'),
        'en_revision': ('🔍 Tu solicitud está en revisión', '#1e40af', '#eff6ff'),
    }
    titulo, color, bg = estado_labels.get(solicitud.estado, ('🔄 Actualización de solicitud', '#374151', '#f9fafb'))
    asunto = f'{titulo} — {t.titulo}'
    html = f"""
    <div style="font-family:Arial,sans-serif;max-width:500px;margin:0 auto;background:#f8fafc;padding:32px;border-radius:16px;">
      <div style="text-align:center;margin-bottom:24px;">
        <h1 style="color:#064e3b;font-size:2rem;margin:0;">🔧 Chambazo</h1>
      </div>
      <div style="background:#fff;border-radius:12px;padding:28px;border:1px solid #e2e8f0;">
        <h2 style="color:{color};font-size:1.2rem;margin:0 0 16px;">{titulo}</h2>
        <div style="background:{bg};border-radius:8px;padding:14px;margin:16px 0;">
          <p style="margin:0;color:{color};font-weight:700;">{t.titulo}</p>
          <p style="margin:4px 0 0;color:#475569;font-size:0.9rem;">📍 {t.ubicacion}</p>
        </div>
        <div style="text-align:center;margin-top:20px;">
          <a href="http://127.0.0.1:8000/" style="background:#064e3b;color:#fff;padding:12px 28px;border-radius:8px;text-decoration:none;font-weight:700;">Ver en Chambazo →</a>
        </div>
      </div>
    </div>
    """
    _enviar_html(asunto, html, [trabajador.email])


def enviar_notif_trabajo_publicado(trabajo):
    """Notifica al contratista que su trabajo se publicó con éxito y despacha alertas push por correo a trabajadores."""
    user = trabajo.contratista
    asunto = f'✅ Oferta Publicada: {trabajo.titulo}'
    html = f"""
    <div style="font-family:Arial,sans-serif;max-width:500px;margin:0 auto;background:#f8fafc;padding:32px;border-radius:16px;">
      <div style="text-align:center;margin-bottom:24px;">
        <h1 style="color:#064e3b;font-size:2rem;margin:0;">🔧 Chambazo</h1>
      </div>
      <div style="background:#fff;border-radius:12px;padding:28px;border:1px solid #e2e8f0;">
        <h2 style="color:#0f172a;font-size:1.2rem;margin:0 0 16px;">¡Tu oferta ya está en vivo!</h2>
        <p style="color:#475569;">Hola {user.first_name or user.username}, los trabajadores ya pueden ver tu oferta:</p>
        <div style="background:#f0fdf4;border-radius:8px;padding:14px;margin:16px 0;border-left:4px solid #10b981;">
          <p style="margin:0;color:#065f46;font-weight:700;font-size:1.05rem;">{trabajo.titulo}</p>
        </div>
        <p style="color:#475569;">Te notificaremos en cuanto recibas nuevas aplicaciones.</p>
        <div style="text-align:center;margin-top:20px;">
          <a href="http://127.0.0.1:8000/contratista/candidatos/" style="background:#064e3b;color:#fff;padding:12px 28px;border-radius:8px;text-decoration:none;font-weight:700;">Ir a mi Panel →</a>
        </div>
      </div>
    </div>
    """
    _enviar_html(asunto, html, [user.email])

    # Notificar por correo (Push Email) a los técnicos y trabajadores activos
    try:
        from django.contrib.auth.models import User
        workers = User.objects.filter(profile__rol='trabajador', is_active=True).exclude(email='').exclude(id=user.id)[:20]
        cat_tag = "🏢 Proyecto en Modo Cuadrilla" if getattr(trabajo, 'es_cuadrilla', False) else "🔨 Nueva Chamba Disponible"
        ico = "🏢" if getattr(trabajo, 'es_cuadrilla', False) else "🔨"
        presupuesto_str = f"${trabajo.presupuesto:.2f} USD" if trabajo.presupuesto else "A convenir"
        for w in workers:
            enviar_notificacion_push_email(
                user=w,
                titulo=f"¡Nueva vacante publicada: {trabajo.titulo}!",
                mensaje=f"Se ha publicado una nueva oportunidad técnica en <strong>{trabajo.ubicacion or 'El Salvador'}</strong> con presupuesto de <strong>{presupuesto_str}</strong> (100% garantizado con custodia Escrow). ¡Postúlate hoy antes de que se cubran las vacantes!",
                cta_texto="Ver Chamba y Postularme",
                cta_url=f"/trabajos/{trabajo.id}/",
                icono=ico,
                categoria=cat_tag
            )
    except Exception:
        pass
    return True

def enviar_notif_trabajo_completado_exito(solicitud, transaccion):
    """Notifica que el trabajo se finalizó y el pago se liberó, enviando recibo."""
    c = solicitud.trabajo.contratista
    w = solicitud.trabajador
    # Correo para el Trabajador
    asunto_w = f'💸 ¡Pago liberado! Trabajo completado'
    html_w = f"""
    <div style="font-family:Arial,sans-serif;max-width:500px;margin:0 auto;background:#f8fafc;padding:32px;border-radius:16px;">
      <div style="text-align:center;margin-bottom:24px;"><h1 style="color:#064e3b;font-size:2rem;margin:0;">🔧 Chambazo</h1></div>
      <div style="background:#fff;border-radius:12px;padding:28px;border:1px solid #e2e8f0;">
        <h2 style="color:#0f172a;font-size:1.2rem;">¡Felicidades {w.username}!</h2>
        <p style="color:#475569;">El contratista ha confirmado la finalización del trabajo <strong>{solicitud.trabajo.titulo}</strong>.</p>
        <div style="background:#ecfdf5;border-radius:8px;padding:14px;margin:16px 0;border-left:4px solid #10b981;">
          <p style="margin:0;color:#065f46;font-weight:700;font-size:1.05rem;">Los fondos (${transaccion.monto}) han sido liberados a tu cuenta.</p>
        </div>
      </div>
    </div>
    """
    _enviar_html(asunto_w, html_w, [w.email])

    # Correo para el Contratista
    asunto_c = f'✅ Trabajo Completado y Pagado'
    html_c = f"""
    <div style="font-family:Arial,sans-serif;max-width:500px;margin:0 auto;background:#f8fafc;padding:32px;border-radius:16px;">
      <div style="text-align:center;margin-bottom:24px;"><h1 style="color:#064e3b;font-size:2rem;margin:0;">🔧 Chambazo</h1></div>
      <div style="background:#fff;border-radius:12px;padding:28px;border:1px solid #e2e8f0;">
        <h2 style="color:#0f172a;font-size:1.2rem;">Trabajo Finalizado</h2>
        <p style="color:#475569;">Has confirmado la entrega de <strong>{solicitud.trabajo.titulo}</strong> y liberado el pago de ${transaccion.monto}.</p>
        <p style="color:#475569;">Puedes descargar el comprobante en PDF desde la plataforma.</p>
      </div>
    </div>
    """
    _enviar_html(asunto_c, html_c, [c.email])


def _pista_error(e):
    """Traduce el error SMTP a algo que se pueda arreglar."""
    t = str(e)
    if '535' in t or 'Username and Password not accepted' in t or 'BadCredentials' in t:
        return ('Gmail rechazó el usuario/contraseña. En el .env, EMAIL_HOST_PASSWORD debe ser una '
                '"Contraseña de aplicación" de 16 letras (no tu contraseña normal) y la cuenta debe tener '
                'verificación en 2 pasos.')
    if '534' in t or '5.7.9' in t:
        return 'Falta activar la verificación en 2 pasos y crear una contraseña de aplicación en la cuenta emisora.'
    if 'timed out' in t.lower() or 'Network is unreachable' in t or 'getaddrinfo' in t:
        return 'No hay salida a smtp.gmail.com:587 (internet, firewall o red de la universidad bloqueando el puerto).'
    if 'Connection unexpectedly closed' in t or 'refused' in t.lower():
        return 'La conexión SMTP fue bloqueada o cerrada. Prueba con otra red o el puerto 465 (SSL).'
    return 'Corre: python manage.py probar_correo  para ver el detalle.'


def _enviar_html(asunto, html_content, destinatarios, async_send=True):
    """Helper interno: envía un correo con cuerpo HTML + texto plano de fallback.
    Usa un hilo de fondo (daemon=True) para evitar bloqueos en solicitudes HTTP (DEF-001 / RNF-01).
    """
    import logging
    logger = logging.getLogger(__name__)
    texto_plano = strip_tags(html_content)
    def _deliver():
        try:
            msg = EmailMultiAlternatives(
                subject=asunto,
                body=texto_plano,
                from_email=get_from_email(),
                to=destinatarios,
            )
            msg.attach_alternative(html_content, "text/html")
            msg.send(fail_silently=False)
            logger.info(f"[Chambazo Email] Enviado a {destinatarios}: {asunto}")
            return True
        except Exception as e:
            logger.error(f"[Chambazo Email] NO SE ENVIÓ a {destinatarios}: {e}\n    → {_pista_error(e)}")
            # Respaldo para desarrollo local: se imprime en consola para ver el código OTP.
            if getattr(settings, 'DEBUG', False):
                print(f"\n{'='*60}")
                print(f"📧 [CHAMBAZO CORREO LOCAL - RESCATE] Para: {', '.join(destinatarios)}")
                print(f"📌 Asunto: {asunto}")
                print(f"📄 Contenido:\n{texto_plano.strip()}")
                print(f"{'='*60}\n")
            return False

    if async_send:
        t = threading.Thread(target=_deliver, daemon=True)
        t.start()
        return True
    return _deliver()



# ── SISTEMA DE NOTIFICACIONES PUSH A CORREO ELECTRÓNICO ──────────────────────
def enviar_notificacion_push_email(user, titulo, mensaje, cta_texto="Ver en Chambazo", cta_url="/", icono="🔔", categoria="Notificación Oficial"):
    """Envía una notificación push con diseño enriquecido directamente al correo del usuario."""
    if not user.email:
        return False
    
    # Respetar si el usuario desactivó notificaciones por correo en su perfil
    if hasattr(user, 'profile') and user.profile.notif_email is False:
        return False

    site_url = getattr(settings, 'SITE_URL', 'http://127.0.0.1:8000')
    if not cta_url.startswith('http'):
        cta_url = f"{site_url.rstrip('/')}/{cta_url.lstrip('/')}"

    nombre = user.get_full_name() or user.username
    asunto = f"{icono} {titulo} — Chambazo SV"

    html = f"""
    <!DOCTYPE html>
    <html lang="es">
    <head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"></head>
    <body style="margin:0;padding:0;background-color:#f1f5f9;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;">
      <div style="max-width:580px;margin:24px auto;background:#ffffff;border-radius:16px;overflow:hidden;box-shadow:0 4px 20px rgba(0,0,0,0.06);border:1px solid #e2e8f0;">
        <!-- Header verde Chambazo -->
        <div style="background:#064e3b;padding:24px 28px;text-align:left;">
          <div style="display:inline-block;background:rgba(255,255,255,0.15);color:#a7f3d0;font-size:11px;font-weight:800;letter-spacing:1px;text-transform:uppercase;padding:4px 10px;border-radius:20px;margin-bottom:8px;">
            {categoria}
          </div>
          <h1 style="color:#ffffff;font-size:20px;font-weight:800;margin:0;line-height:1.3;">
            {icono} {titulo}
          </h1>
          <div style="color:#6ee7b7;font-size:12px;margin-top:4px;">
            Chambazo El Salvador · Plataforma de Trabajo Formal & Técnico
          </div>
        </div>

        <!-- Cuerpo del mensaje -->
        <div style="padding:28px;color:#334155;line-height:1.6;">
          <p style="font-size:15px;margin-top:0;color:#0f172a;font-weight:600;">
            ¡Hola, {nombre}! 👋
          </p>
          <div style="background:#f8fafc;border-left:4px solid #10b981;border-radius:0 10px 10px 0;padding:16px 18px;margin:18px 0;font-size:14px;color:#1e293b;line-height:1.55;">
            {mensaje}
          </div>

          <!-- Botón de acción principal -->
          <div style="text-align:center;margin:30px 0 20px;">
            <a href="{cta_url}" style="display:inline-block;background:#064e3b;color:#ffffff;text-decoration:none;font-weight:700;font-size:14px;padding:12px 28px;border-radius:8px;box-shadow:0 3px 8px rgba(6,78,59,0.25);">
              {cta_texto} →
            </a>
          </div>
          
          <p style="font-size:12px;color:#64748b;text-align:center;margin-top:20px;">
            Mantente conectado a tu cuenta para no perderte oportunidades laborales y resguardos Escrow.
          </p>
        </div>

        <!-- Footer -->
        <div style="background:#f8fafc;padding:16px 28px;border-top:1px solid #e2e8f0;font-size:11px;color:#94a3b8;text-align:center;">
          © 2026 Chambazo El Salvador · Soporte en línea 24/7 en San Salvador, Santa Tecla y AMSS.<br>
          Recibes este correo porque tienes activas las notificaciones automáticas en tu perfil.
        </div>
      </div>
    </body>
    </html>
    """
    return _enviar_html(asunto, html, [user.email])


def enviar_push_masivo(tipo, titulo, mensaje, cta_texto="Ver en Chambazo", cta_url="/", rol_filtro="todos"):
    """Envía notificaciones push por correo a una lista de usuarios según su rol."""
    from django.contrib.auth.models import User
    qs = User.objects.filter(is_active=True).exclude(email='').select_related('profile')
    if rol_filtro in ['trabajador', 'contratista']:
        qs = qs.filter(profile__rol=rol_filtro)

    iconos = {
        'motivacional': '⚡',
        'trabajo_nuevo': '🔨',
        'proyecto_nuevo': '🏢',
        'sistema': '📢',
    }
    categorias = {
        'motivacional': '💪 Mensaje Motivacional del Día',
        'trabajo_nuevo': '🔨 Nueva Oportunidad Laboral',
        'proyecto_nuevo': '🏢 Nuevo Proyecto de Cuadrilla',
        'sistema': '📢 Aviso Oficial de la Comunidad',
    }

    icono = iconos.get(tipo, '🔔')
    categoria = categorias.get(tipo, 'Notificación Push Chambazo')

    enviados = 0
    for u in qs:
        try:
            enviar_notificacion_push_email(
                user=u,
                titulo=titulo,
                mensaje=mensaje,
                cta_texto=cta_texto,
                cta_url=cta_url,
                icono=icono,
                categoria=categoria
            )
            enviados += 1
        except Exception:
            pass
    return enviados
