from django.conf import settings

from . import ayuda


def _menu_lateral(request, user, profile):
    """Qué menú lateral mostrar en pantallas compartidas. El administrador conserva el menú de la sección
    por la que viene (panel de administración o vista de trabajador); por defecto, el de administración."""
    if profile.rol == 'contratista':
        return 'contratista'
    if profile.rol == 'administrador' or user.is_staff:
        return request.session.get('vista_menu', 'admin')
    return 'trabajador'


def global_settings(request):
    """Variables disponibles en todas las plantillas: llave de mapas, tutorial y ayuda."""
    ctx = {
        'GOOGLE_MAPS_KEY': getattr(settings, 'GOOGLE_MAPS_API_KEY', ''),
    }
    user = getattr(request, 'user', None)
    if user is not None and user.is_authenticated:
        profile = getattr(user, 'profile', None)
        if profile is not None:
            rol = ayuda.rol_de(profile)
            titulo, frases = ayuda.ayuda_para(request, profile)
            ctx['menu_lateral'] = _menu_lateral(request, user, profile)
            ctx['tutorial_pasos'] = ayuda.TUTORIAL[rol]
            ctx['tutorial_auto'] = not profile.onboarding_completado
            ctx['ayuda_titulo'] = titulo
            ctx['ayuda_frases'] = frases
            # Se calcula solo si una plantilla lo usa (consultas a la BD)
            ctx['primeros_pasos'] = lambda: dict(zip(('pasos', 'avance'), ayuda.primeros_pasos(user)))
    return ctx
