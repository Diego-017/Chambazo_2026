"""Contenido de ayuda de Chambazo: tutorial por rol, ayuda por pantalla y primeros pasos.

Todo el texto está pensado para personas con poca experiencia con aplicaciones:
frases cortas, una idea por paso y sin términos técnicos.
"""

# ── Tutorial de bienvenida, por rol ───────────────────────────────────────────
TUTORIAL = {
    'trabajador': [
        {'icono': '👋', 'titulo': 'Bienvenido a Chambazo',
         'texto': 'Aquí encuentras chambas cerca de ti y cobras seguro. Te explicamos en 5 pasos cortos. Puedes volver a verlo cuando quieras con el botón ❓.'},
        {'icono': '👤', 'titulo': '1. Arma tu perfil',
         'texto': 'Pon tu foto, tu teléfono y lo que sabes hacer (albañilería, electricidad, plomería…). Mientras más completo, más te llaman.'},
        {'icono': '🪪', 'titulo': '2. Verifica tu identidad',
         'texto': 'Sube una foto de tu DUI y una selfie. Con esto recibes la insignia verde y las empresas confían en ti.'},
        {'icono': '🔍', 'titulo': '3. Busca una chamba',
         'texto': 'En "Buscar empleos" ves las ofertas. Toca una para ver el pago, el lugar y los días.'},
        {'icono': '✋', 'titulo': '4. Postúlate con un toque',
         'texto': 'Si te interesa, toca "Aplicar". La empresa recibe tu perfil y te avisa por aquí si te elige.'},
        {'icono': '💵', 'titulo': '5. Cobra seguro',
         'texto': 'La empresa deja el pago guardado antes de que empieces. Cuando terminas y aprueban, el dinero es tuyo y lo retiras a tu banco.'},
    ],
    'contratista': [
        {'icono': '👋', 'titulo': 'Bienvenido a Chambazo',
         'texto': 'Aquí publicas tus chambas y encuentras gente de confianza. Te explicamos en 5 pasos cortos. Puedes repetirlo con el botón ❓.'},
        {'icono': '🏢', 'titulo': '1. Completa tu perfil',
         'texto': 'Escribe el nombre de tu empresa o tu nombre, teléfono y zona. Los trabajadores confían más en perfiles completos.'},
        {'icono': '🪪', 'titulo': '2. Verifica tu identidad',
         'texto': 'Sube tu DUI (o NIT si eres empresa). Es necesario antes de publicar una oferta.'},
        {'icono': '📝', 'titulo': '3. Publica una chamba',
         'texto': 'Toca "Publicar", escribe qué necesitas, cuánto pagas y dónde. Marca el lugar en el mapa.'},
        {'icono': '⚖️', 'titulo': '4. Compara y elige',
         'texto': 'Verás quién aplicó. Compara sus datos lado a lado y elige a la persona que mejor encaje.'},
        {'icono': '🔒', 'titulo': '5. Paga protegido',
         'texto': 'Dejas el dinero guardado en Chambazo. Se libera al trabajador solo cuando tú apruebas que el trabajo quedó bien.'},
    ],
    'administrador': [
        {'icono': '👋', 'titulo': 'Bienvenido, administrador',
         'texto': 'Desde aquí cuidas la plataforma. Te mostramos lo básico en 4 pasos. Puedes repetirlo con el botón ❓.'},
        {'icono': '🛡️', 'titulo': '1. Revisa lo pendiente',
         'texto': 'En el menú, "Moderación" y "Validar KYC" tienen un número rojo o verde cuando hay algo esperando. Si no hay número, no hay pendientes.'},
        {'icono': '🪪', 'titulo': '2. Verifica identidades',
         'texto': 'Compara la foto del DUI con la selfie. Si todo cuadra, toca "Aprobar identidad". Si no, "Pedir corrección" y elige el motivo.'},
        {'icono': '💸', 'titulo': '3. Confirma los retiros',
         'texto': 'En "Tesorería" ves quién pidió retirar dinero. Haz la transferencia y luego toca "Confirmar". El trabajador recibe un aviso.'},
        {'icono': '🔐', 'titulo': '4. Protege tu cuenta',
         'texto': 'Activa la verificación en 2 pasos en Configuración. Tú manejas dinero y datos de otras personas.'},
    ],
}

# ── Ayuda por pantalla (clave = nombre de la URL) ─────────────────────────────
AYUDA_PAGINA = {
    'home_trabajador': ('Buscar empleos', [
        'Aquí ves las chambas disponibles.', 'Toca una oferta para ver el pago, el lugar y los días.',
        'Usa los filtros de arriba para ver solo tu zona o tu oficio.']),
    'trabajo_detalle': ('Detalle de la chamba', [
        'Lee cuánto pagan, dónde es y cuántos días.', 'Si te sirve, toca "Aplicar".',
        'Toca el corazón para guardarla y verla después en "Guardados".']),
    'aplicar_trabajo': ('Aplicar a una chamba', [
        'Escribe un mensaje corto diciendo por qué eres bueno para esto.', 'Revisa tu tarifa y toca "Enviar".',
        'Después puedes seguir el estado en "Mis solicitudes".']),
    'mis_solicitudes': ('Mis solicitudes', [
        'Aquí ves a qué chambas aplicaste.', 'La barra de colores muestra en qué paso va cada una.',
        'Cuando te acepten, aparecerá un aviso.']),
    'ganancias': ('Mis ganancias', [
        'Ves cuánto dinero llevas ganado y cuánto puedes retirar.', 'Para retirar, toca "Retirar" y pon tu cuenta de banco.',
        'Un administrador confirma la transferencia y te avisa.']),
    'perfil_trabajador': ('Mi perfil', [
        'Así te ven las empresas.', 'Si falta algo, la barra de porcentaje te dice qué completar.']),
    'editar_perfil': ('Editar perfil', [
        'Llena tus datos y toca "Guardar" al final.', 'Pon tu foto y tus habilidades: es lo que más ayuda a que te elijan.']),
    'solicitar_verificacion': ('Verificar identidad', [
        'Sube foto del frente y reverso de tu DUI.', 'Luego una selfie sosteniendo tu DUI, con buena luz.',
        'Revisamos y te avisamos. Es para que todos estén seguros.']),
    'mensajes': ('Mensajes', [
        'Aquí hablas con la empresa o el trabajador.', 'Toca una conversación y escribe abajo.']),
    'mi_agenda': ('Mi agenda', ['Aquí ves tus chambas por fecha.', 'Toca un día para ver qué tienes ese día.']),
    'notificaciones': ('Avisos', ['Aquí llegan los avisos: si te aceptaron, si te pagaron, mensajes nuevos.']),
    'guardados': ('Guardados', ['Las chambas que guardaste con el corazón están aquí.']),
    'logros': ('Logros', ['Ganas insignias al completar trabajos y verificar tu perfil.']),
    'planes': ('Planes', ['Compara los planes y elige el que te sirva.', 'Puedes cambiar de plan cuando quieras.']),
    'panel_contratista': ('Panel principal', [
        'Resumen de tus ofertas y candidatos.', 'Toca "Publicar" para crear una nueva chamba.',
        'Los números te dicen cuánta gente aplicó.']),
    'publicar_trabajo': ('Publicar una chamba', [
        'Llena el título, qué se va a hacer, cuánto pagas y dónde.', 'Mientras más claro, mejores candidatos recibes.',
        'Toca "Publicar" al final.']),
    'candidatos': ('Candidatos', [
        'Estas son las personas que aplicaron.', 'Toca "Comparar" para verlos lado a lado.',
        'Elige a uno, o descarta con un motivo.']),
    'comparar_candidatos': ('Comparar candidatos', [
        'Cada columna es una persona.', 'Fíjate en experiencia, tarifa y calificación.', 'Toca "Seleccionar" en el que elijas.']),
    'buscar_trabajadores': ('Buscar trabajadores', [
        'Busca por oficio o zona.', 'Toca un perfil para verlo y, si te gusta, invítalo a tu chamba.']),
    'depositar_escrow': ('Dejar el pago protegido', [
        'El dinero queda guardado, no se lo damos todavía al trabajador.', 'Se libera cuando tú apruebes el trabajo.']),
    'gestionar_trabajo': ('Chamba en marcha', [
        'Aquí sigues el avance del trabajo.', 'Cuando termine, revisa y toca "Liberar pago".',
        'Si hay un problema, usa "Abrir disputa".']),
    'centro_ayuda': ('Centro de ayuda', ['Escribe tu duda en el buscador.', 'O abre una pregunta de la lista.']),
    'configuracion_sistema': ('Configuración', [
        'Cambia entre modo claro y oscuro.', 'Elige qué avisos quieres recibir.', 'Activa aquí la verificación en 2 pasos.']),
    'panel_admin': ('Centro de control', [
        'Aquí ves el resumen de toda la plataforma.', 'Los números del menú son cosas esperando tu revisión.',
        'Si no hay número, todo está al día.']),
}

AYUDA_ADMIN_TAB = {
    'moderacion': ('Moderación', ['Aquí aparecen las ofertas que necesitan tu aprobación.', 'Toca "Aprobar" si está bien o "Rechazar" si no.']),
    'kyc': ('Verificar identidades', [
        'Compara la foto del DUI con la selfie.', '"Aprobar identidad" si todo cuadra.',
        '"Pedir corrección" si hay que repetir: elige el motivo.']),
    'escrow': ('Tesorería y retiros', [
        'Abajo ves quién pidió retirar dinero.', 'Haz la transferencia y toca "Confirmar".']),
    'usuarios': ('Usuarios y strikes', [
        'Busca a una persona y aplica un strike si rompió las reglas.', 'Con 3 strikes la cuenta se suspende sola.']),
    'seguridad': ('Seguridad', ['Revisa si tu verificación en 2 pasos está activa.']),
}

AYUDA_GENERICA = ('Ayuda', ['Si te pierdes, toca el menú de la izquierda.', 'Para hablar con una persona, entra al Centro de ayuda.'])


def rol_de(profile):
    return profile.rol if profile.rol in TUTORIAL else 'trabajador'


def ayuda_para(request, profile):
    """(titulo, [frases]) para la pantalla actual."""
    match = getattr(request, 'resolver_match', None)
    nombre = match.url_name if match else None
    if nombre == 'panel_admin':
        tab = request.GET.get('tab', 'resumen')
        if tab in AYUDA_ADMIN_TAB:
            return AYUDA_ADMIN_TAB[tab]
    return AYUDA_PAGINA.get(nombre, AYUDA_GENERICA)


def primeros_pasos(user):
    """Lista de pasos con estado real: [{'texto','hecho','url'}] y avance en %."""
    from django.urls import reverse
    from .models import Trabajo, Solicitud, UserProfile
    p = user.profile
    pasos = []
    if p.rol == 'trabajador':
        pasos = [
            ('Completa tu perfil', p.completitud_perfil >= 80, reverse('editar_perfil')),
            ('Verifica tu identidad (DUI)', p.verificado, reverse('solicitar_verificacion')),
            ('Aplica a tu primera chamba', Solicitud.objects.filter(trabajador=user).exists(), reverse('home_trabajador')),
            ('Completa tu primer trabajo', Solicitud.objects.filter(trabajador=user, estado='completado').exists(), reverse('mis_solicitudes')),
        ]
    elif p.rol == 'contratista':
        pasos = [
            ('Completa tu perfil', p.completitud_perfil >= 80, reverse('perfil_contratista')),
            ('Verifica tu identidad', p.verificado, reverse('solicitar_verificacion')),
            ('Publica tu primera chamba', Trabajo.objects.filter(contratista=user).exists(), reverse('publicar_trabajo')),
            ('Recibe tu primer candidato', Solicitud.objects.filter(trabajo__contratista=user).exists(), reverse('candidatos_general')),
        ]
    elif p.rol == 'administrador':
        pasos = [
            ('Activa tu verificación en 2 pasos', bool(p.two_factor_enabled), reverse('configuracion_sistema')),
            ('Revisa las identidades pendientes',
             not UserProfile.objects.filter(verificacion_estado='pendiente').exists(), reverse('panel_admin') + '?tab=kyc'),
        ]
    lista = [{'texto': t, 'hecho': bool(h), 'url': u} for t, h, u in pasos]
    total = len(lista) or 1
    return lista, int(sum(1 for x in lista if x['hecho']) / total * 100)
