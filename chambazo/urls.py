from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter
from core import views, api_views

# Router de la API RESTful
router = DefaultRouter()
router.register(r'trabajos', api_views.TrabajoViewSet, basename='api_trabajo')
router.register(r'perfiles', api_views.UserProfileViewSet, basename='api_perfil')
router.register(r'solicitudes', api_views.SolicitudViewSet, basename='api_solicitud')
router.register(r'resenas', api_views.ResenaViewSet, basename='api_resena')
router.register(r'galeria', api_views.GaleriaItemViewSet, basename='api_galeria')

urlpatterns = [
    path('admin/', admin.site.urls),
    # Auth
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('recuperar-password/', views.recuperar_password, name='recuperar_password'),
    path('reset-password/<str:token>/', views.reset_password, name='reset_password'),
    # Registro
    path('registro/', views.registro_step1, name='registro_step1'),
    path('registro/paso2/', views.registro_step2, name='registro_step2'),
    path('registro/paso3/', views.registro_step3, name='registro_step3'),
    path('registro/verificar-email/', views.verificar_email, name='verificar_email'),
    # Home / trabajador
    path('', views.home, name='home'),
    path('inicio/', views.home_trabajador, name='home_trabajador'),
    path('trabajo/<int:pk>/', views.trabajo_detalle, name='trabajo_detalle'),
    path('trabajo/<int:pk>/aplicar/', views.aplicar_trabajo, name='aplicar_trabajo'),
    path('trabajo/<int:pk>/aplicar-rapido/', views.aplicar_rapido, name='aplicar_rapido'),
    path('solicitud/<int:pk>/pagar/', views.pagar_solicitud, name='pagar_solicitud'),
    # Escrow y Gestión del Trabajo Activo
    path('solicitud/<int:sol_pk>/escrow/', views.depositar_escrow, name='depositar_escrow'),
    path('solicitud/<int:sol_pk>/contrato/crear/', views.crear_contrato_digital, name='crear_contrato_digital'),
    path('solicitud/<int:sol_pk>/contrato/firmar/', views.firmar_contrato, name='firmar_contrato'),
    path('solicitud/<int:sol_pk>/gestionar/', views.gestionar_trabajo, name='gestionar_trabajo'),
    path('solicitud/<int:sol_pk>/disputa/', views.abrir_disputa, name='abrir_disputa'),
    path('disputa/<int:disputa_pk>/resolver/', views.resolver_disputa, name='resolver_disputa'),
    path('soporte/mediacion/', views.mediacion_soporte, name='mediacion_soporte'),
    # Panel de Administrador
    path('admin-chambazo/', views.panel_admin, name='panel_admin'),
    path('admin-chambazo/usuarios/', views.admin_usuarios, name='admin_usuarios'),
    path('admin-chambazo/usuarios/<int:user_pk>/toggle-activo/', views.admin_toggle_usuario_activo, name='admin_toggle_usuario_activo'),
    path('admin-chambazo/reportes/', views.admin_reportes, name='admin_reportes'),
    path('admin-chambazo/reportes/<int:reporte_pk>/resolver/', views.admin_resolver_reporte, name='admin_resolver_reporte'),
    path('usuario/<int:user_pk>/reportar/', views.reportar_usuario, name='reportar_usuario'),
    # KYC Verificación de Identidad
    path('solicitar-verificacion/', views.solicitar_verificacion, name='solicitar_verificacion'),
    path('soporte/verificar-kyc/', views.consola_verificacion_admin, name='consola_verificacion_admin'),
    path('soporte/verificar-kyc/<int:user_pk>/resolver/', views.resolver_verificacion, name='resolver_verificacion'),
    path('solicitud/<int:sol_pk>/liberar-pago/', views.liberar_fondos_escrow, name='liberar_fondos_escrow'),
    path('escrow/<int:pk>/pdf/', views.descargar_comprobante_pdf, name='descargar_comprobante_pdf'),
    path('trabajo/<int:pk>/enviada/', views.solicitud_enviada, name='solicitud_enviada'),
    path('trabajo/<int:pk>/guardar/', views.toggle_guardado, name='toggle_guardado'),
    path('trabajos/urgentes/', views.trabajos_urgentes, name='trabajos_urgentes'),
    path('guardados/', views.guardados, name='guardados'),
    path('solicitudes/', views.mis_solicitudes, name='mis_solicitudes'),
    path('ganancias/', views.ganancias, name='ganancias'),
    path('ganancias/retirar/', views.retirar_fondos_bancarios, name='retirar_fondos_bancarios'),
    path('pase-qr-caseta/', views.pase_qr_caseta, name='pase_qr_caseta'),
    path('modo-cuadrilla/', views.modo_cuadrilla, name='modo_cuadrilla'),
    path('modo-cuadrilla/unirse/<int:plaza_pk>/', views.unirse_cuadrilla, name='unirse_cuadrilla'),
    path('constancia-digital/', views.constancia_digital, name='constancia_digital'),
    path('constancia-digital/compartir/', views.compartir_constancia, name='compartir_constancia'),
    path('herramientas-obra/', views.herramientas_obra, name='herramientas_obra'),
    path('herramientas-obra/agregar/', views.herramientas_agregar_material, name='herramientas_agregar_material'),
    path('herramientas-obra/toggle/<int:pk>/', views.herramientas_toggle_material, name='herramientas_toggle_material'),
    path('herramientas-obra/generar-acta/', views.herramientas_generar_acta, name='herramientas_generar_acta'),
    path('logros/', views.logros, name='logros'),
    # Mensajes (compartido)
    path('mensajes/', views.mensajes, name='mensajes'),
    path('mensajes/<int:sol_pk>/', views.mensajes, name='mensajes_chat'),
    path('mensajes/eliminar/<int:msg_pk>/', views.eliminar_mensaje, name='eliminar_mensaje'),
    # Perfil trabajador
    path('perfil/', views.perfil_trabajador, name='perfil_trabajador'),
    path('perfil/editar/', views.editar_perfil, name='editar_perfil'),
    path('perfil/<int:user_pk>/', views.perfil_publico, name='perfil_publico'),
    path('perfil/disponibilidad/', views.toggle_disponibilidad, name='toggle_disponibilidad'),
    # Portafolio / Galería
    path('portafolio/', views.galeria_gestionar, name='galeria_gestionar'),
    path('portafolio/<int:pk>/eliminar/', views.galeria_eliminar, name='galeria_eliminar'),
    # Reseñas y Contratos
    path('resena/crear/<int:sol_pk>/', views.crear_resena_solicitud, name='crear_resena_solicitud'),
    path('contrato/<int:sol_pk>/', views.comprobante_contrato, name='comprobante_contrato'),
    # Notificaciones (compartido)
    path('notificaciones/', views.notificaciones, name='notificaciones'),
    path('notificaciones/<int:pk>/leer/', views.marcar_notif_leida, name='marcar_notif_leida'),
    # Contratista
    path('contratista/', views.panel_contratista, name='panel_contratista'),
    path('contratista/publicar/', views.publicar_trabajo, name='publicar_trabajo'),
    path('contratista/trabajo/<int:pk>/pagar/', views.pagar_trabajo, name='pagar_trabajo'),
    path('contratista/trabajo/<int:pk>/editar/', views.editar_trabajo, name='editar_trabajo'),
    path('contratista/trabajo/<int:pk>/candidatos/', views.candidatos, name='candidatos'),
    path('contratista/candidatos/', views.candidatos_general, name='candidatos_general'),
    path('contratista/solicitud/<int:sol_pk>/estado/<str:nuevo_estado>/',
         views.cambiar_estado_solicitud, name='cambiar_estado_solicitud'),
    path('contratista/buscar-trabajadores/', views.buscar_trabajadores, name='buscar_trabajadores'),
    path('contratista/invitar/<int:user_pk>/', views.invitar_trabajador, name='invitar_trabajador'),
    path('contratista/estadisticas/', views.estadisticas, name='estadisticas'),
    path('contratista/mi-empresa/', views.mi_empresa, name='mi_empresa'),
    path('contratista/perfil/', views.perfil_contratista, name='perfil_contratista'),
    # Nuevos Módulos Contratista (PDF)
    path('contratista/pago-protegido/', views.contratista_pago_protegido, name='contratista_pago_protegido'),
    path('contratista/pago-protegido/aprobar/<int:sol_pk>/', views.contratista_aprobar_pago, name='contratista_aprobar_pago_sol'),
    path('contratista/pago-protegido/aprobar/', views.contratista_aprobar_pago, name='contratista_aprobar_pago'),
    path('contratista/pases-qr/', views.contratista_pases_qr, name='contratista_pases_qr'),
    path('contratista/pases-qr/emitir/', views.contratista_emitir_pase_qr, name='contratista_emitir_pase_qr'),
    path('contratista/asistencia-obra/', views.asistencia_obra, name='asistencia_obra'),
    path('contratista/presupuestos-dte/', views.presupuestos_dte, name='presupuestos_dte'),
    path('contratista/garantias-soporte/', views.garantias_soporte, name='garantias_soporte'),
    path('contratista/talento-favorito/', views.talento_favorito, name='talento_favorito'),
    path('contratista/sucursales-permisos/', views.sucursales_permisos, name='sucursales_permisos'),
    path('contratista/sucursales/crear/', views.crear_sucursal_permiso, name='crear_sucursal_permiso'),
    # Acciones de Administración (PDF)
    path('admin-chambazo/moderacion/<int:trabajo_pk>/<str:accion>/', views.admin_moderar_trabajo, name='admin_moderar_trabajo'),
    path('admin-chambazo/kyc/<int:user_pk>/<str:accion>/', views.admin_moderar_kyc, name='admin_moderar_kyc'),
    path('admin-chambazo/retiro/<int:retiro_pk>/confirmar/', views.admin_confirmar_retiro, name='admin_confirmar_retiro'),
    path('admin-chambazo/cupo/<int:user_pk>/extra/', views.admin_otorgar_cupo_extra, name='admin_otorgar_cupo_extra'),
    path('admin-chambazo/strike/<int:user_pk>/aplicar/', views.admin_aplicar_strike, name='admin_aplicar_strike'),
    path('admin-chambazo/constancia/validar/', views.admin_validar_constancia_api, name='admin_validar_constancia_api'),
    path('admin-chambazo/exportar/<str:tipo>/', views.admin_exportar, name='admin_exportar'),
    path('admin-chambazo/respaldar/', views.admin_respaldar, name='admin_respaldar'),
    path('admin-chambazo/catalogo/<str:tipo>/guardar/', views.admin_catalogo_guardar, name='admin_catalogo_guardar'),
    path('admin-chambazo/catalogo/<str:tipo>/<int:pk>/borrar/', views.admin_catalogo_borrar, name='admin_catalogo_borrar'),
    path('admin-chambazo/persona/<int:user_pk>/', views.admin_persona, name='admin_persona'),
    path('admin-chambazo/push-email/', views.admin_enviar_push_email, name='admin_enviar_push_email'),
    # Legal
    path('terminos/', views.terminos_condiciones, name='terminos_condiciones'),
    path('privacidad/', views.politica_privacidad, name='politica_privacidad'),
    # Asistente
    path('asistente/', views.asistente, name='asistente'),
    path('asistente/responder/', views.asistente_responder, name='asistente_responder'),
    # Mi Agenda y Calendario
    path('agenda/', views.mi_agenda, name='mi_agenda'),
    # Sprint 3: Candidatos, Comparador, CVs, Preferencias y Moderación
    path('candidatos/solicitud/<int:sol_pk>/descartar/', views.descartar_candidato, name='descartar_candidato'),
    path('candidatos/descargar-cv/<int:user_pk>/', views.descargar_cv_candidato, name='descargar_cv_candidato'),
    path('contratista/trabajo/<int:pk>/comparar/', views.comparar_candidatos, name='comparar_candidatos'),
    path('preferencias/notificaciones/', views.preferencias_notificaciones, name='preferencias_notificaciones'),
    path('configuracion/', views.configuracion_sistema, name='configuracion_sistema'),
    path('api/notificaciones/en-vivo/', views.api_notificaciones_en_vivo, name='api_notificaciones_en_vivo'),
    # Feed Profesional: Inicio y Noticias del Gremio SV
    path('inicio/noticias/', views.inicio_noticias, name='inicio_noticias'),
    path('feed/recomendar/<int:pk>/', views.feed_recomendar, name='feed_recomendar'),
    path('feed/guardar/<int:pk>/', views.feed_guardar, name='feed_guardar'),
    path('feed/comentar/<int:pk>/', views.feed_comentar, name='feed_comentar'),
    path('feed/votar-encuesta/', views.feed_votar_encuesta, name='feed_votar_encuesta'),
    path('onboarding/completar/', views.completar_onboarding, name='completar_onboarding'),
    path('resena/<int:resena_pk>/reportar/', views.reportar_resena, name='reportar_resena'),
    # Planes de Suscripción
    path('planes/', views.planes, name='planes'),
    path('planes/suscribir/<slug:plan_slug>/', views.suscribir_plan, name='suscribir_plan'),
    path('api/mi-plan/', views.mi_plan, name='mi_plan'),
    # Sprint 4: Seguridad, Privacidad y Centro de Ayuda
    path('login/2fa/', views.login_2fa_view, name='login_2fa'),
    path('seguridad/2fa/toggle/', views.seguridad_2fa_toggle, name='seguridad_2fa_toggle'),
    path('resena/<int:pk>/responder/', views.responder_resena, name='responder_resena'),
    path('ayuda/', views.centro_ayuda, name='centro_ayuda'),
    path('ayuda/buscar/', views.ayuda_buscar, name='ayuda_buscar'),
    path('ayuda/faq/<int:pk>/votar/', views.faq_votar, name='faq_votar'),
    path('ayuda/soporte/', views.soporte_contacto, name='soporte_contacto'),
    path('tutorial/completar/', views.completar_tutorial, name='completar_tutorial'),
    path('ajustes/privacidad/', views.ajustes_privacidad, name='ajustes_privacidad'),
    path('cuenta/eliminar/', views.solicitar_baja_cuenta, name='solicitar_baja_cuenta'),
    path('cuenta/cancelar-baja/', views.cancelar_baja_cuenta, name='cancelar_baja_cuenta'),
    # Sprint 4: Endpoints API para Postman y JMeter
    path('api/v1/auth/2fa/generate/', api_views.Generate2FAAPIView.as_view(), name='api_2fa_generate'),
    path('api/v1/auth/2fa/verify/', api_views.Verify2FAAPIView.as_view(), name='api_2fa_verify'),
    path('api/v1/ayuda/buscar/', api_views.AyudaBuscarAPIView.as_view(), name='api_ayuda_buscar'),
    path('api/v1/ayuda/faq/<int:pk>/votar/', api_views.FAQVotarAPIView.as_view(), name='api_faq_votar'),
    # API RESTful v1
    path('api/v1/', include(router.urls)),
    path('api/v1/stats/', api_views.PlataformaStatsAPIView.as_view(), name='api_stats'),
    path('api/v1/calendario/', api_views.CalendarioEventosAPIView.as_view(), name='api_calendario'),
]

urlpatterns += static(settings.STATIC_URL, document_root=settings.BASE_DIR / 'static')
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)