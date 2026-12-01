"""Recuerda qué menú lateral está usando un administrador, para que no cambie solo al pasar
por pantallas compartidas (Inicio y noticias, Mi plan, Ajustes, Centro de ayuda…)."""

# Pantallas propias del trabajador: al entrar, el administrador "está viendo" el menú de trabajador
VISTAS_TRABAJADOR = {
    'home_trabajador', 'mis_solicitudes', 'ganancias', 'trabajos_urgentes', 'guardados', 'mensajes', 'mensajes_chat',
    'mi_agenda', 'pase_qr_caseta', 'modo_cuadrilla', 'constancia_digital', 'herramientas_obra', 'perfil_trabajador',
    'editar_perfil', 'galeria_gestionar', 'solicitar_verificacion', 'notificaciones', 'preferencias_notificaciones',
    'trabajo_detalle', 'aplicar_trabajo', 'asistente',
}
# Pantallas propias del panel de administración
VISTAS_ADMIN = {'panel_admin', 'mediacion_soporte', 'consola_verificacion_admin'}


class MenuLateralMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        return self.get_response(request)

    def process_view(self, request, view_func, view_args, view_kwargs):
        user = getattr(request, 'user', None)
        if user is None or not user.is_authenticated or not hasattr(request, 'session'):
            return None
        nombre = getattr(request.resolver_match, 'url_name', '') or ''
        vista = None
        if nombre in VISTAS_TRABAJADOR:
            vista = 'trabajador'
        elif nombre in VISTAS_ADMIN or nombre.startswith('admin_'):
            vista = 'admin'
        elif request.GET.get('panel') == 'admin':
            vista = 'admin'
        if vista and request.session.get('vista_menu') != vista:
            request.session['vista_menu'] = vista
        return None
