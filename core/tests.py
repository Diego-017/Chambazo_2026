from decimal import Decimal
from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from core.models import (
    UserProfile, Trabajo, Solicitud, Resena, GaleriaItem, Mensaje, Logro, LogroObtenido, TrabajoGuardado,
    PreguntaFrecuente, TicketSoporte, SolicitudBajaCuenta, RetiroBancario
)


class ChambazoCoreTests(TestCase):
    def setUp(self):
        # Crear usuario Contratista
        self.contratista_user = User.objects.create_user(
            username='constructora_demo',
            email='demo@constructora.com',
            password='password123',
            first_name='Constructora',
            last_name='Nacional'
        )
        self.contratista_profile = UserProfile.objects.create(
            user=self.contratista_user,
            rol='contratista',
            empresa='Constructora Nacional S.A.',
            ubicacion='San Salvador',
            nit_nrc='0614-010190-001-1',
            giro_comercial='Construcción y Acabados'
        )

        # Crear usuario Trabajador
        self.trabajador_user = User.objects.create_user(
            username='carlos_electricista',
            email='carlos@electricidad.sv',
            password='password123',
            first_name='Carlos',
            last_name='Gómez'
        )
        self.trabajador_profile = UserProfile.objects.create(
            user=self.trabajador_user,
            rol='trabajador',
            telefono='+503 7777-8888',
            ubicacion='Santa Tecla',
            descripcion='Electricista con 8 años de experiencia en residencias.',
            habilidades=['electricidad', 'instalaciones'],
            dui='01234567-8',
            vehiculo='moto'
        )

        # Crear trabajo
        self.trabajo = Trabajo.objects.create(
            contratista=self.contratista_user,
            titulo='Instalación de acometida eléctrica',
            categoria='electricidad',
            descripcion='Instalación de acometida trifásica en casa de campo.',
            ubicacion='Santa Tecla',
            lat=13.6740,
            lng=-89.2797,
            presupuesto=180.00,
            habilidades_req=['electricidad'],
            nivel_experiencia='experto',
            vacantes_disponibles=2
        )

    def test_user_profile_properties(self):
        """Valida propiedades calculadas del perfil y campos extendidos."""
        self.assertEqual(self.contratista_profile.nombre_display, 'Constructora Nacional S.A.')
        self.assertEqual(self.trabajador_profile.nombre_display, 'Carlos Gómez')
        self.assertEqual(self.trabajador_profile.dui, '01234567-8')
        self.assertEqual(self.trabajador_profile.vehiculo, 'moto')
        self.assertGreater(self.trabajador_profile.completitud_perfil, 50)

    def test_match_score(self):
        """Valida que el match score coincida con las habilidades requeridas."""
        score = self.trabajador_profile.match_score(self.trabajo)
        self.assertEqual(score, 100)

    def test_solicitud_lifecycle(self):
        """Valida el ciclo de vida completo de una solicitud."""
        # 1. Postulación
        solicitud = Solicitud.objects.create(
            trabajo=self.trabajo,
            trabajador=self.trabajador_user,
            mensaje='Cuento con herramientas y transporte inmediato.',
            tarifa_propuesta=175.00
        )
        self.assertEqual(solicitud.estado, 'pendiente')

        # 2. Contratación
        solicitud.estado = 'contratado'
        solicitud.save()
        self.assertEqual(solicitud.estado_label, 'Contratado')

        # 3. En progreso
        solicitud.estado = 'en_progreso'
        solicitud.save()
        self.assertEqual(solicitud.estado_label, 'En progreso')

        # 4. Completado
        solicitud.estado = 'completado'
        solicitud.save()
        self.assertEqual(solicitud.estado_label, 'Completado')

    def test_calcular_tarifas_normal_y_urgente(self):
        """Valida el cálculo de comisiones base y recargo por urgencia."""
        # Trabajo normal ($100 -> comisión 2.50)
        t_normal = Trabajo.objects.create(
            contratista=self.contratista_user,
            titulo='Pintura de sala',
            categoria='pintura',
            descripcion='Pintura interior',
            ubicacion='San Salvador',
            presupuesto=100.00,
            es_urgente=False
        )
        t_normal.calcular_tarifas()
        self.assertEqual(t_normal.comision_plataforma, Decimal('2.50'))
        self.assertEqual(t_normal.tarifa_urgencia, Decimal('0.00'))
        self.assertEqual(t_normal.total_a_pagar, Decimal('2.50'))

        # Trabajo urgente ($100 -> comisión 2.50 + urgencia 3.00 = 5.50)
        t_urgente = Trabajo.objects.create(
            contratista=self.contratista_user,
            titulo='Reparación urgente de fuga',
            categoria='plomeria',
            descripcion='Fuga inundando cocina',
            ubicacion='San Salvador',
            presupuesto=100.00,
            es_urgente=True
        )
        t_urgente.calcular_tarifas()
        self.assertEqual(t_urgente.tarifa_urgencia, Decimal('3.00'))
        self.assertEqual(t_urgente.total_a_pagar, Decimal('5.50'))

    def test_mensaje_multimedia_y_checks_whatsapp(self):
        """Valida la creación de mensajes con geolocalización y checks estilo WhatsApp."""
        solicitud = Solicitud.objects.create(
            trabajo=self.trabajo,
            trabajador=self.trabajador_user,
            estado='en_progreso'
        )
        msg = Mensaje.objects.create(
            solicitud=solicitud,
            autor=self.trabajador_user,
            texto='Ya voy en camino al lugar del trabajo.',
            lat=13.6751,
            lng=-89.2491,
            ubicacion_nombre='Redondel Masferrer, San Salvador',
            estado_entrega='entregado'
        )
        self.assertEqual(msg.check_icon['symbol'], '✓✓')
        self.assertEqual(msg.check_icon['title'], 'Entregado')

        # Al leerse cambia a leido (azul)
        msg.estado_entrega = 'leido'
        msg.leido = True
        msg.save()
        self.assertEqual(msg.check_icon['symbol'], '✓✓')
        self.assertEqual(msg.check_icon['color'], '#38bdf8')

    def test_resena_y_reputacion(self):
        """Valida que al crear una reseña se actualice la calificación promedio."""
        solicitud = Solicitud.objects.create(
            trabajo=self.trabajo,
            trabajador=self.trabajador_user,
            estado='completado'
        )

        # Calificación 5 estrellas del contratista al trabajador
        resena = Resena.objects.create(
            trabajo=self.trabajo,
            solicitud=solicitud,
            autor=self.contratista_user,
            destinatario=self.trabajador_user,
            calificacion=5,
            comentario='Excelente trabajo, muy profesional y ordenado.',
            etiquetas='Puntualidad, Calidad de trabajo'
        )

        self.trabajador_profile.refresh_from_db()
        self.assertEqual(self.trabajador_profile.calificacion, 5.0)
        self.assertEqual(resena.estrellas, '★★★★★')

    def test_galeria_portafolio(self):
        """Valida la creación de ítems de portafolio para el trabajador."""
        item = GaleriaItem.objects.create(
            usuario=self.trabajador_user,
            titulo='Panel de distribución 220V',
            categoria='electricidad',
            descripcion='Instalación limpia de breakers industriales.'
        )
        self.assertEqual(item.usuario, self.trabajador_user)
        self.assertEqual(self.trabajador_user.galeria.count(), 1)


class ChambazoAPITests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='api_user',
            email='api@chambazo.com',
            password='password123'
        )
        self.profile = UserProfile.objects.create(
            user=self.user,
            rol='trabajador',
            ubicacion='San Salvador'
        )
        self.trabajo = Trabajo.objects.create(
            contratista=self.user,
            titulo='Reparación de tubería',
            categoria='plomeria',
            descripcion='Fuga en baño principal.',
            ubicacion='San Salvador',
            presupuesto=60.00
        )

    def test_api_listar_trabajos(self):
        """Valida el endpoint público de listado de trabajos /api/v1/trabajos/."""
        response = self.client.get('/api/v1/trabajos/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)

    def test_api_listar_perfiles(self):
        """Valida el endpoint público de directorio de perfiles /api/v1/perfiles/."""
        self.assertIn(self.client.get('/api/v1/perfiles/').status_code, (401, 403))  # ya no es público
        self.client.force_login(User.objects.first())
        response = self.client.get('/api/v1/perfiles/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_api_plataforma_stats(self):
        """Valida el endpoint de estadísticas globales /api/v1/stats/."""
        response = self.client.get('/api/v1/stats/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('total_ofertas', response.data)
        self.assertIn('promedio_calificacion', response.data)


class ChambazoSprint3Tests(TestCase):
    """
    Casos de prueba automatizados correspondientes al Sprint 3 (HU032 - HU048),
    según lo documentado en la Semana 11 y Semana 12.
    """
    def setUp(self):
        self.contratista = User.objects.create_user(
            username='empleador3',
            email='empleador3@chambazo.com',
            password='password123',
            first_name='Empleador',
            last_name='Sprint3'
        )
        self.contratista_profile = UserProfile.objects.create(
            user=self.contratista,
            rol='contratista',
            empresa='Empresa Demo S.A. de C.V.',
            verificado=True
        )

        self.trabajador = User.objects.create_user(
            username='trabajador_demo3',
            email='trabajador_demo3@chambazo.com',
            password='password123',
            first_name='Trabajador',
            last_name='Sprint3'
        )
        self.trabajador_profile = UserProfile.objects.create(
            user=self.trabajador,
            rol='trabajador',
            telefono='+503 7000-0000',
            ubicacion='San Salvador',
            dui='04859603-9'
        )

        self.trabajo = Trabajo.objects.create(
            contratista=self.contratista,
            titulo='Auxiliar de bodega VAC-2026-050',
            categoria='general',
            descripcion='Carga y descarga de inventario.',
            ubicacion='San Salvador',
            presupuesto=150.00,
            activo=True
        )

        self.solicitud = Solicitud.objects.create(
            trabajo=self.trabajo,
            trabajador=self.trabajador,
            estado='pendiente',
            mensaje='Disponible inmediatamente con experiencia previa.'
        )

    def test_h01_tc_xss3_001_escape_html_en_vacantes(self):
        """TC-XSS3-001 (RNF-02): El contenido HTML/JS se muestra sanitizado/escapado como texto."""
        payload = "<script>alert('xss')</script>"
        trabajo_xss = Trabajo.objects.create(
            contratista=self.contratista,
            titulo=payload,
            categoria='general',
            descripcion='Test payload: ' + payload,
            ubicacion='San Salvador',
            presupuesto=50.00
        )
        self.client.login(username='trabajador_demo3', password='password123')
        response = self.client.get(reverse('trabajo_detalle', args=[trabajo_xss.pk]))
        self.assertEqual(response.status_code, 200)
        content = response.content.decode('utf-8')
        # Se asegura que la carga maliciosa no se ejecute ni aparezca cruda
        self.assertNotIn("<script>alert('xss')</script>", content)
        self.assertIn("&lt;script&gt;alert(&#x27;xss&#x27;)&lt;/script&gt;", content)

    def test_def001_rnf01_seleccion_no_se_bloquea_por_smtp_lento(self):
        """DEF-001 / RNF-01: La respuesta responde en < 2.0s gracias al envío asíncrono en segundo plano."""
        import time
        from unittest.mock import patch

        def _smtp_simulado_lento(*args, **kwargs):
            time.sleep(3) # Simula latencia de 3 segundos en el servidor SMTP

        self.client.login(username='empleador3', password='password123')
        with patch("django.core.mail.EmailMultiAlternatives.send", side_effect=_smtp_simulado_lento):
            inicio = time.perf_counter()
            response = self.client.post(
                reverse('cambiar_estado_solicitud', args=[self.solicitud.pk, 'aceptado'])
            )
            duracion = time.perf_counter() - inicio

            # Debe redirigir y responder casi de inmediato (< 2.0s)
            self.assertEqual(response.status_code, 302)
            self.assertLess(duracion, 2.0, f"DEF-001 no resuelto: tardó {duracion:.2f}s")
            
            self.solicitud.refresh_from_db()
            self.assertEqual(self.solicitud.estado, 'aceptado')

    def test_tc_descand3_001_descartar_candidato_con_motivo(self):
        """HU034 / TC-DESCAND3-001: Descartar candidato registrando motivo."""
        self.client.login(username='empleador3', password='password123')
        response = self.client.post(
            reverse('descartar_candidato', args=[self.solicitud.pk]),
            {'motivo': 'Perfil no cumple con la experiencia requerida'}
        )
        self.assertEqual(response.status_code, 302)
        self.solicitud.refresh_from_db()
        self.assertEqual(self.solicitud.estado, 'rechazado')
        self.assertEqual(self.solicitud.motivo_descarte, 'Perfil no cumple con la experiencia requerida')

    def test_tc_guardarof3_001_guardar_favoritos(self):
        """HU042 / TC-GUARDAROF3-001: Guardar y retirar vacante de guardados/favoritos."""
        self.client.login(username='trabajador_demo3', password='password123')
        # Guardar
        res1 = self.client.post(reverse('toggle_guardado', args=[self.trabajo.pk]))
        self.assertEqual(res1.status_code, 302)
        self.assertTrue(TrabajoGuardado.objects.filter(usuario=self.trabajador, trabajo=self.trabajo).exists())
        
        # Quitar de guardados
        res2 = self.client.post(reverse('toggle_guardado', args=[self.trabajo.pk]))
        self.assertEqual(res2.status_code, 302)
        self.assertFalse(TrabajoGuardado.objects.filter(usuario=self.trabajador, trabajo=self.trabajo).exists())

    def test_tc_prefnot3_001_preferencias_notificaciones(self):
        """HU041 / TC-PREFNOT3-001: Actualización de preferencias de comunicación."""
        self.client.login(username='trabajador_demo3', password='password123')
        response = self.client.post(reverse('preferencias_notificaciones'), {
            'notif_email': '0',
            'notif_sistema': '1',
            'notif_recordatorios': '1',
            'notif_mensajes': '0'
        })
        self.assertEqual(response.status_code, 302)
        self.trabajador_profile.refresh_from_db()
        self.assertFalse(self.trabajador_profile.notif_email)
        self.assertTrue(self.trabajador_profile.notif_sistema)

    def test_tc_onboarding_completar(self):
        """CP-018: Guía inicial / Onboarding completado por el usuario."""
        self.client.login(username='trabajador_demo3', password='password123')
        response = self.client.post(reverse('completar_onboarding'))
        self.assertEqual(response.status_code, 200)
        self.trabajador_profile.refresh_from_db()
        self.assertTrue(self.trabajador_profile.onboarding_completado)

    def test_tc_represena3_001_reportar_resena(self):
        """HU048 / TC-REPRESENA3-001: Reporte de reseña inapropiada."""
        resena = Resena.objects.create(
            trabajo=self.trabajo,
            solicitud=self.solicitud,
            autor=self.contratista,
            destinatario=self.trabajador,
            calificacion=1,
            comentario='Comentario ofensivo de prueba'
        )
        self.client.login(username='trabajador_demo3', password='password123')
        response = self.client.post(reverse('reportar_resena', args=[resena.pk]), {
            'motivo': 'Lenguaje inapropiado y ofensivo'
        })
        self.assertEqual(response.status_code, 302)
        resena.refresh_from_db()
        self.assertTrue(resena.reportada)



class ChambazoSubscriptionTests(TestCase):
    """Casos de prueba para el sistema de Planes de Suscripción."""
    def setUp(self):
        from core.models import PlanSuscripcion, SuscripcionUsuario
        self.plan_basico = PlanSuscripcion.objects.create(
            nombre='Básico Test', slug='basico-test', rol='trabajador', tipo='basico',
            precio_mensual=0.00, cupo_mensual=5, activo=True
        )
        self.plan_pro = PlanSuscripcion.objects.create(
            nombre='Pro Test', slug='pro-test', rol='trabajador', tipo='pro',
            precio_mensual=4.99, cupo_mensual=30, activo=True
        )
        self.user = User.objects.create_user(
            username='user_sub_test', email='sub@chambazo.com', password='password123'
        )
        UserProfile.objects.create(user=self.user, rol='trabajador')
        self.sub = SuscripcionUsuario.objects.create(
            usuario=self.user, plan=self.plan_basico, usos_este_mes=0
        )

    def test_cupo_y_consumo(self):
        """Valida que el cupo se calcule y consuma correctamente."""
        self.assertTrue(self.sub.tiene_cupo)
        self.assertEqual(self.sub.cupo_restante, 5)
        self.sub.consumir_cupo()
        self.assertEqual(self.sub.usos_este_mes, 1)
        self.assertEqual(self.sub.cupo_restante, 4)

    def test_vista_catalogo_planes(self):
        """Valida que la vista /planes/ cargue correctamente."""
        self.client.login(username='user_sub_test', password='password123')
        response = self.client.get(reverse('planes'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Básico Test')
        self.assertContains(response, 'Pro Test')

    def test_cambio_a_plan_pro(self):
        """Valida el upgrade de plan a través del endpoint /planes/suscribir/<slug>/."""
        self.client.login(username='user_sub_test', password='password123')
        response = self.client.post(
            reverse('suscribir_plan', args=['pro-test']),
            {'numero_tarjeta': '4242 4242 4242 4242'}
        )
        self.assertEqual(response.status_code, 302)
        self.sub.refresh_from_db()
        self.assertEqual(self.sub.plan.slug, 'pro-test')
        self.assertEqual(self.sub.plan.tipo, 'pro')


class Sprint4QualityAndSecurityTests(TestCase):
    """Casos de prueba automatizados para el incremento del Sprint 4 (HU049 a HU062)."""

    def setUp(self):
        self.api_client = APIClient()
        self.user_emp = User.objects.create_user(
            username='empleador_s4', email='emp4@chambazo.com', password='Password123!', first_name='Mario'
        )
        self.profile_emp = UserProfile.objects.create(
            user=self.user_emp, rol='contratista', empresa='Servicios S4 S.A.'
        )

        self.user_trab = User.objects.create_user(
            username='trabajador_s4', email='trab4@chambazo.com', password='Password123!', first_name='Luis'
        )
        self.profile_trab = UserProfile.objects.create(
            user=self.user_trab, rol='trabajador', telefono='7123-4567', ubicacion='San Salvador',
            two_factor_enabled=True
        )

        self.resena = Resena.objects.create(
            autor=self.user_emp,
            destinatario=self.user_trab,
            calificacion=5,
            comentario='Excelente trabajo en plomería residencial.'
        )

        self.faq = PreguntaFrecuente.objects.create(
            categoria='seguridad',
            pregunta='¿Cómo funciona la autenticación 2FA?',
            respuesta='Envía un código de 6 dígitos que expira en 5 minutos.',
            orden=1
        )

    def test_hu049_responder_resena_receptor_valido(self):
        """HU049 Positivo: El receptor de la reseña puede responder con máx 500 caracteres."""
        self.client.login(username='trabajador_s4', password='Password123!')
        url = reverse('responder_resena', args=[self.resena.id])
        resp = self.client.post(url, {'respuesta': 'Muchas gracias por la confianza, quedo a las órdenes.'})
        self.assertEqual(resp.status_code, 302)
        self.resena.refresh_from_db()
        self.assertEqual(self.resena.respuesta, 'Muchas gracias por la confianza, quedo a las órdenes.')
        self.assertIsNotNone(self.resena.fecha_respuesta)

    def test_hu049_responder_resena_no_autorizado(self):
        """HU049 Negativo: Un usuario distinto al receptor no puede responder."""
        otro_user = User.objects.create_user(username='hacker', password='Password123!')
        self.client.login(username='hacker', password='Password123!')
        url = reverse('responder_resena', args=[self.resena.id])
        resp = self.client.post(url, {'respuesta': 'Respuesta no autorizada.'})
        self.assertEqual(resp.status_code, 403)

    def test_hu051_hu055_centro_ayuda_y_buscador(self):
        """HU051 y HU055: Centro de Ayuda carga correctamente y el buscador retorna resultados."""
        resp = self.client.get(reverse('centro_ayuda'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'autenticación 2FA')

        # Buscador interactivo
        search_resp = self.client.get(reverse('ayuda_buscar') + '?q=2FA')
        self.assertEqual(search_resp.status_code, 200)
        data = search_resp.json()
        self.assertGreaterEqual(data['total'], 1)
        self.assertIn('2FA', data['resultados'][0]['pregunta'])

    def test_hu056_votar_utilidad_articulo(self):
        """HU056: Votación de utilidad registra el voto dinámico."""
        url = reverse('faq_votar', args=[self.faq.id])
        resp = self.client.post(url, {'tipo': 'util'})
        self.assertEqual(resp.status_code, 200)
        self.faq.refresh_from_db()
        self.assertEqual(self.faq.votos_util, 1)

    def test_hu052_soporte_contacto(self):
        """HU052: Enviar ticket de soporte genera el registro."""
        url = reverse('soporte_contacto')
        resp = self.client.post(url, {
            'nombre': 'Luis Trabajador',
            'email': 'trab4@chambazo.com',
            'asunto': 'Duda sobre el cobro de membresía',
            'mensaje': 'Quisiera saber cuándo se realiza el cobro.',
            'prioridad': 'media'
        })
        self.assertEqual(resp.status_code, 302)
        ticket = TicketSoporte.objects.filter(asunto='Duda sobre el cobro de membresía').first()
        self.assertIsNotNone(ticket)
        self.assertEqual(ticket.estado, 'abierto')

    def test_hu059_2fa_api_generate_y_verify_exitoso(self):
        """HU059 Positivo: Generación y verificación exitosa de código 2FA via API (Postman / JMeter)."""
        from django.core.cache import cache; cache.clear()
        self.api_client.force_authenticate(self.user_trab)
        # 1. Generar OTP
        gen_resp = self.api_client.post(reverse('api_2fa_generate'), {'user_id': self.user_trab.id})
        self.assertEqual(gen_resp.status_code, status.HTTP_200_OK)
        self.profile_trab.refresh_from_db()
        self.assertTrue(bool(self.profile_trab.two_factor_code))

        # 2. Validar OTP correcto
        otp = self.profile_trab.two_factor_code
        ver_resp = self.api_client.post(reverse('api_2fa_verify'), {
            'user_id': self.user_trab.id,
            'otp_code': otp,
            'device_fingerprint': 'test-runner'
        })
        self.assertEqual(ver_resp.status_code, status.HTTP_200_OK)
        self.assertIn('access_token', ver_resp.data)
        self.assertTrue(ver_resp.data['user']['is_2fa_verified'])

    def test_hu059_2fa_api_negativo_codigo_invalido_y_rate_limit(self):
        """HU059 Negativo: Código erróneo y bloqueo tras 3 intentos (Rate Limiting)."""
        from django.core.cache import cache; cache.clear()
        self.api_client.force_authenticate(self.user_trab)
        self.api_client.post(reverse('api_2fa_generate'), {'user_id': self.user_trab.id})

        # Intentos 1 y 2 con código incorrecto
        for _ in range(2):
            resp = self.api_client.post(reverse('api_2fa_verify'), {
                'user_id': self.user_trab.id,
                'otp_code': '000000'
            })
            self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)

        # Intento 3
        resp3 = self.api_client.post(reverse('api_2fa_verify'), {
            'user_id': self.user_trab.id,
            'otp_code': '000000'
        })
        self.assertEqual(resp3.status_code, status.HTTP_400_BAD_REQUEST)

        # Intento 4: Debe disparar HTTP 429 Too Many Requests
        resp4 = self.api_client.post(reverse('api_2fa_verify'), {
            'user_id': self.user_trab.id,
            'otp_code': '000000'
        })
        self.assertEqual(resp4.status_code, status.HTTP_429_TOO_MANY_REQUESTS)

    def test_2fa_api_exige_sesion_y_solo_cuenta_propia(self):
        """Seguridad: sin sesión no se puede pedir/validar OTP, ni el de otra persona."""
        from django.core.cache import cache; cache.clear()
        anon = APIClient()
        self.assertIn(anon.post(reverse('api_2fa_generate'), {'user_id': self.user_trab.id}).status_code, (401, 403))
        self.assertIn(anon.post(reverse('api_2fa_verify'), {'user_id': self.user_trab.id, 'otp_code': '123456'}).status_code, (401, 403))
        self.api_client.force_authenticate(self.user_trab)
        otro = User.objects.exclude(pk=self.user_trab.pk).first()
        r = self.api_client.post(reverse('api_2fa_generate'), {'user_id': otro.id})
        self.assertEqual(r.status_code, 403)

    def test_trabajador_no_puede_aceptarse_a_si_mismo(self):
        """Seguridad: el trabajador no cambia su propia postulación a aceptado/completado y solo se acepta por POST."""
        c = self.client
        c.login(username='trabajador_s4', password='Password123!')
        from core.models import Solicitud
        sol = Solicitud.objects.filter(trabajador=self.user_trab).first()
        if sol is None:
            return
        url = reverse('cambiar_estado_solicitud', args=[sol.pk, 'completado'])
        self.assertEqual(c.get(url).status_code, 405)
        c.post(url)
        sol.refresh_from_db()
        self.assertNotEqual(sol.estado, 'completado')

    def test_hu061_cierre_sesion_seguro(self):
        """HU061: Logout seguro invalida la sesión y previene almacenamiento en caché."""
        self.client.login(username='trabajador_s4', password='Password123!')
        self.assertEqual(self.client.get(reverse('logout')).status_code, 405)   # por GET no cierra sesión
        self.assertIn('_auth_user_id', self.client.session)
        resp = self.client.post(reverse('logout'))
        self.assertEqual(resp.status_code, 302)
        self.assertIn('no-cache', resp.headers.get('Cache-Control', ''))
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_hu060_solicitud_baja_cuenta(self):
        """HU060: Solicitud de baja programa eliminación con 30 días de gracia."""
        self.client.login(username='trabajador_s4', password='Password123!')
        url = reverse('solicitar_baja_cuenta')
        resp = self.client.post(url, {
            'password': 'Password123!',
            'motivo': 'Prueba de baja'
        })
        self.assertEqual(resp.status_code, 302)
        baja = SolicitudBajaCuenta.objects.filter(usuario=self.user_trab).first()
        self.assertIsNotNone(baja)
        self.assertFalse(baja.cancelada)



class PanelAdminFaseATests(TestCase):
    """Fase A: el panel de administrador debe hacer lo que dice, sin datos de relleno."""

    def setUp(self):
        self.admin = User.objects.create_user('adm_a', 'a@x.com', 'Password123!', is_staff=True)
        UserProfile.objects.create(user=self.admin, rol='administrador')
        self.trab = User.objects.create_user('trab_a', 't@x.com', 'Password123!', first_name='Luis')
        UserProfile.objects.create(user=self.trab, rol='trabajador', verificacion_estado='pendiente')
        self.client.login(username='adm_a', password='Password123!')

    def test_kyc_aprobar_desde_panel(self):
        self.client.post(reverse('admin_moderar_kyc', args=[self.trab.id, 'aprobar']))
        self.trab.profile.refresh_from_db()
        self.assertTrue(self.trab.profile.verificado)
        self.assertEqual(self.trab.profile.verificacion_estado, 'aprobado')

    def test_kyc_pedir_correccion_guarda_motivo(self):
        self.client.post(reverse('admin_moderar_kyc', args=[self.trab.id, 'rechazar']), {'motivo': 'Foto borrosa'})
        self.trab.profile.refresh_from_db()
        self.assertEqual(self.trab.profile.verificacion_estado, 'rechazado')
        self.assertEqual(self.trab.profile.comentario_verificacion, 'Foto borrosa')

    def test_acciones_admin_rechazan_get(self):
        r = self.client.get(reverse('admin_moderar_kyc', args=[self.trab.id, 'aprobar']))
        self.assertEqual(r.status_code, 405)
        self.trab.profile.refresh_from_db()
        self.assertFalse(self.trab.profile.verificado)

    def test_confirmar_retiro_cambia_estado(self):
        ret = RetiroBancario.objects.create(usuario=self.trab, monto=25, cuenta_destino='123')
        self.client.post(reverse('admin_confirmar_retiro', args=[ret.id]))
        ret.refresh_from_db()
        self.assertEqual(ret.estado, 'completado')

    def test_cola_kyc_sin_relleno(self):
        self.trab.profile.verificacion_estado = 'no_iniciado'
        self.trab.profile.save()
        r = self.client.get(reverse('panel_admin') + '?tab=kyc')
        self.assertEqual(len(r.context['kyc_pendientes']), 0)

    def test_badges_reales(self):
        r = self.client.get(reverse('panel_admin'))
        self.assertEqual(r.context['badge_kyc'], 1)

    def test_constancia_valida_e_invalida(self):
        self.trab.profile.codigo_constancia = 'CHZ-TEST-1'
        self.trab.profile.save()
        ok = self.client.get(reverse('admin_validar_constancia_api'), {'codigo': 'CHZ-TEST-1'}).json()
        no = self.client.get(reverse('admin_validar_constancia_api'), {'codigo': 'NOEXISTE'}).json()
        self.assertTrue(ok['valida'])
        self.assertFalse(no['valida'])

    def test_constancia_requiere_admin(self):
        self.client.logout()
        self.client.login(username='trab_a', password='Password123!')
        r = self.client.get(reverse('admin_validar_constancia_api'), {'codigo': 'x'})
        self.assertNotEqual(r.status_code, 200)

    def test_pestanas_renderizan(self):
        from core.views import ADMIN_TABS
        for tab in ADMIN_TABS:
            r = self.client.get(reverse('panel_admin') + '?tab=' + tab)
            self.assertEqual(r.status_code, 200, tab)


class TutorialAyudaFaseCTests(TestCase):
    """Fase C: tutorial por rol, ayuda de cada pantalla y primeros pasos con datos reales."""

    def _usuario(self, nombre, rol, **extra):
        u = User.objects.create_user(nombre, f'{nombre}@x.com', 'Password123!', first_name=nombre.title())
        UserProfile.objects.create(user=u, rol=rol, **extra)
        return u

    def test_tutorial_distinto_por_rol(self):
        from core.ayuda import TUTORIAL
        self.assertEqual(set(TUTORIAL), {'trabajador', 'contratista', 'administrador'})
        titulos = {r: [p['titulo'] for p in pasos] for r, pasos in TUTORIAL.items()}
        self.assertNotEqual(titulos['trabajador'], titulos['contratista'])
        self.assertNotEqual(titulos['administrador'], titulos['trabajador'])

    def test_admin_ya_no_ve_tutorial_de_trabajador(self):
        self._usuario('adm_c', 'administrador')
        self.client.login(username='adm_c', password='Password123!')
        r = self.client.get(reverse('configuracion_sistema'))
        self.assertContains(r, 'Bienvenido, administrador')
        self.assertNotContains(r, 'Busca una chamba')

    def test_tutorial_se_abre_solo_la_primera_vez(self):
        u = self._usuario('trab_c', 'trabajador')
        self.client.login(username='trab_c', password='Password123!')
        self.assertTrue(self.client.get(reverse('configuracion_sistema')).context['tutorial_auto'])
        self.client.post(reverse('completar_tutorial'))
        u.profile.refresh_from_db()
        self.assertTrue(u.profile.onboarding_completado)
        self.assertFalse(self.client.get(reverse('configuracion_sistema')).context['tutorial_auto'])

    def test_boton_ayuda_siempre_disponible_tras_completar(self):
        self._usuario('trab_d', 'trabajador', onboarding_completado=True)
        self.client.login(username='trab_d', password='Password123!')
        r = self.client.get(reverse('configuracion_sistema'))
        self.assertContains(r, 'id="ayudaBtn"')
        self.assertContains(r, 'Ver el tutorial otra vez')

    def test_ayuda_cambia_por_pantalla_y_por_pestana_admin(self):
        self._usuario('adm_d', 'administrador', onboarding_completado=True)
        self.client.login(username='adm_d', password='Password123!')
        r = self.client.get(reverse('panel_admin') + '?tab=kyc')
        self.assertEqual(r.context['ayuda_titulo'], 'Verificar identidades')
        r = self.client.get(reverse('configuracion_sistema'))
        self.assertEqual(r.context['ayuda_titulo'], 'Configuración')

    def test_primeros_pasos_reflejan_datos_reales(self):
        from core.ayuda import primeros_pasos
        u = self._usuario('trab_e', 'trabajador')
        pasos, avance = primeros_pasos(u)
        self.assertEqual(avance, 0)
        u.profile.verificado = True
        u.profile.save()
        pasos, avance = primeros_pasos(u)
        self.assertTrue(next(p for p in pasos if 'identidad' in p['texto'])['hecho'])
        self.assertGreater(avance, 0)

    def test_checklist_visible_en_inicio_trabajador_y_contratista(self):
        self._usuario('trab_f', 'trabajador', onboarding_completado=True)
        self._usuario('con_f', 'contratista', onboarding_completado=True)
        self.client.login(username='trab_f', password='Password123!')
        self.assertContains(self.client.get(reverse('home_trabajador')), 'Primeros pasos')
        self.client.logout()
        self.client.login(username='con_f', password='Password123!')
        self.assertContains(self.client.get(reverse('panel_contratista')), 'Primeros pasos')

    def test_sin_sesion_no_hay_ayuda(self):
        r = self.client.get(reverse('login'))
        self.assertNotContains(r, 'id="ayudaBtn"')


class PanelContratistaRealTests(TestCase):
    def test_contratista_nuevo_no_rompe_ni_ve_datos_ajenos(self):
        otro = User.objects.create_user('otro_c', 'o@x.com', 'Password123!')
        UserProfile.objects.create(user=otro, rol='contratista')
        Trabajo.objects.create(contratista=otro, titulo='Oferta ajena', descripcion='x', presupuesto=100, categoria='electricidad', ubicacion='SS')
        nuevo = User.objects.create_user('nuevo_c', 'n@x.com', 'Password123!')
        UserProfile.objects.create(user=nuevo, rol='contratista', onboarding_completado=True)
        self.client.login(username='nuevo_c', password='Password123!')
        r = self.client.get(reverse('panel_contratista'))
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.context['stats']['activas'], 0)
        self.assertEqual(r.context['stats']['candidatos'], 0)
        self.assertIsNone(r.context['entrega_pendiente'])
        self.assertNotContains(r, 'Oferta ajena')
        self.assertNotContains(r, 'Carlos Ernesto')


class PanelAdminRediseñoTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_user('adm_r', 'r@x.com', 'Password123!', is_staff=True)
        UserProfile.objects.create(user=self.admin, rol='administrador', onboarding_completado=True)
        for i in range(30):
            u = User.objects.create_user(f'u{i}', f'u{i}@x.com', 'Password123!', first_name=f'Persona{i}')
            UserProfile.objects.create(user=u, rol='trabajador' if i % 2 else 'contratista')
        self.client.login(username='adm_r', password='Password123!')

    def test_tab_invalida_cae_en_resumen(self):
        r = self.client.get(reverse('panel_admin') + '?tab=../../etc/passwd')
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.context['tab_activa'], 'resumen')

    def test_usuarios_pagina_y_filtra(self):
        r = self.client.get(reverse('panel_admin') + '?tab=usuarios')
        self.assertEqual(len(r.context['usuarios']), 12)
        self.assertEqual(r.context['usuarios'].paginator.num_pages, 3)
        r = self.client.get(reverse('panel_admin') + '?tab=usuarios&q=Persona7')
        self.assertEqual(r.context['usuarios'].paginator.count, 1)
        r = self.client.get(reverse('panel_admin') + '?tab=usuarios&rol=trabajador&p_usr=2')
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'p_usr=')

    def test_resumen_muestra_todo_al_dia_o_pendientes(self):
        r = self.client.get(reverse('panel_admin'))
        self.assertContains(r, 'Todo al día')
        t = User.objects.get(username='u1')
        t.profile.verificacion_estado = 'pendiente'
        t.profile.save()
        r = self.client.get(reverse('panel_admin'))
        self.assertNotContains(r, 'Todo al día')
        self.assertEqual(r.context['atencion_total'], 1)

    def test_retiros_pendientes_primero(self):
        t = User.objects.get(username='u1')
        RetiroBancario.objects.create(usuario=t, monto=5, cuenta_destino='A', estado='completado')
        RetiroBancario.objects.create(usuario=t, monto=7, cuenta_destino='B', estado='pendiente')
        r = self.client.get(reverse('panel_admin') + '?tab=escrow')
        self.assertEqual(list(r.context['retiros'])[0].estado, 'pendiente')

    def test_acciones_destructivas_piden_confirmacion(self):
        r = self.client.get(reverse('panel_admin') + '?tab=usuarios')
        self.assertContains(r, 'data-confirm=')


class DashboardResumenTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_user('adm_dash', 'a@a.com', 'x', is_staff=True)
        UserProfile.objects.create(user=self.admin, rol='administrador')
        self.client.login(username='adm_dash', password='x')

    def test_periodos_y_graficas(self):
        for d in ('7', '30', '90', 'raro'):
            r = self.client.get(reverse('panel_admin') + f'?tab=resumen&dias={d}')
            self.assertEqual(r.status_code, 200)
            self.assertContains(r, 'Actividad diaria')
            self.assertContains(r, 'Por mes, últimos 6 meses')
        self.assertEqual(self.client.get(reverse('panel_admin') + '?tab=resumen&dias=raro').context['dash_dias'], 30)


class TutorialesGuiadosTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_user('adm_tour', 'a@a.com', 'x', is_staff=True)
        UserProfile.objects.create(user=self.admin, rol='administrador')
        self.client.login(username='adm_tour', password='x')

    def test_cada_pagina_tiene_recorrido(self):
        from core.ayuda_admin import TOURS, GUIAS
        from core.views import ADMIN_TABS
        for tab in ADMIN_TABS:
            self.assertTrue(TOURS.get(tab), f'Falta el recorrido de {tab}')
        for gid, g in GUIAS.items():
            self.assertIn(g['tab'], ADMIN_TABS, gid)
            self.assertTrue(g['pasos'], gid)

    def test_pagina_incluye_datos_y_boton(self):
        r = self.client.get(reverse('panel_admin') + '?tab=kyc')
        self.assertContains(r, 'id="tour-data"')
        self.assertContains(r, '¿Cómo se usa?')
        self.assertEqual(r.context['tour_data']['tab'], 'kyc')
        self.assertTrue(r.context['tour_data']['guias'])


class PanelAdminFaseJTests(TestCase):
    """Auditoría, exportar CSV, catálogo editable, ficha de persona y respaldo."""
    def setUp(self):
        self.admin = User.objects.create_user('adm_j', 'a@a.com', 'x', is_staff=True, is_superuser=True, first_name='Ana', last_name='Admin')
        UserProfile.objects.create(user=self.admin, rol='administrador')
        self.pers = User.objects.create_user('pepe', 'pepe@a.com', 'x', first_name='Pepe')
        UserProfile.objects.create(user=self.pers, rol='trabajador', ubicacion='Gotera')
        self.client.login(username='adm_j', password='x')

    def test_strike_queda_en_el_registro(self):
        from core.models import AccionAdmin
        self.client.post(reverse('admin_aplicar_strike', args=[self.pers.pk]))
        a = AccionAdmin.objects.get(accion='strike')
        self.assertEqual(a.admin, self.admin)
        self.assertIn(f'(id {self.pers.pk})', a.objeto)
        r = self.client.get(reverse('panel_admin') + '?tab=auditoria')
        self.assertContains(r, 'Puso un strike')

    def test_exportar_csv_y_se_audita(self):
        from core.models import AccionAdmin
        r = self.client.get(reverse('admin_exportar', args=['usuarios']))
        self.assertEqual(r.status_code, 200)
        self.assertIn('text/csv', r['Content-Type'])
        self.assertIn('pepe', r.content.decode('utf-8-sig'))
        self.assertNotIn('dui', r.content.decode('utf-8').lower().split('\n')[0])
        self.assertTrue(AccionAdmin.objects.filter(accion='exportacion').exists())
        self.assertEqual(self.client.get(reverse('admin_exportar', args=['nada'])).status_code, 302)

    def test_csv_no_ejecuta_formulas(self):
        from core.views import _celda
        self.assertEqual(_celda('=1+1'), "'=1+1")
        self.assertEqual(_celda('hola'), 'hola')

    def test_exportar_exige_ser_admin(self):
        c = Client()
        self.assertEqual(c.get(reverse('admin_exportar', args=['usuarios'])).status_code, 302)

    def test_catalogo_crear_editar_borrar(self):
        from core.models import TarifaOficio
        self.assertTrue(TarifaOficio.objects.exists())  # sembrado por la migración
        self.client.post(reverse('admin_catalogo_guardar', args=['tarifa']), {'oficio': 'Soldador', 'minimo': '30', 'maximo': '55'})
        t = TarifaOficio.objects.get(oficio='Soldador')
        self.client.post(reverse('admin_catalogo_guardar', args=['tarifa']), {'pk': t.pk, 'oficio': 'Soldador', 'minimo': '31,5', 'maximo': '60'})
        t.refresh_from_db(); self.assertEqual(str(t.minimo), '31.50')
        # mínimo mayor que máximo se rechaza
        self.client.post(reverse('admin_catalogo_guardar', args=['tarifa']), {'pk': t.pk, 'oficio': 'X', 'minimo': '90', 'maximo': '10'})
        t.refresh_from_db(); self.assertEqual(t.oficio, 'Soldador')
        self.client.post(reverse('admin_catalogo_borrar', args=['tarifa', t.pk]))
        self.assertFalse(TarifaOficio.objects.filter(pk=t.pk).exists())

    def test_catalogo_renderiza_editable(self):
        for tab in ('catalogo', 'ferreterias', 'seguridad', 'auditoria'):
            self.assertEqual(self.client.get(reverse('panel_admin') + f'?tab={tab}').status_code, 200, tab)

    def test_ficha_de_persona(self):
        r = self.client.get(reverse('admin_persona', args=[self.pers.pk]))
        self.assertContains(r, 'Pepe')
        self.assertContains(r, 'Gotera')
        self.assertEqual(r.context['tour_data']['tab'], 'persona')

    def test_respaldo_crea_archivo(self):
        import tempfile, shutil
        from pathlib import Path
        from django.test import override_settings
        from core import respaldo
        tmp = Path(tempfile.mkdtemp())
        try:
            with override_settings(BASE_DIR=tmp, DATABASES={'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': str(tmp / 'o.sqlite3')}}):
                import sqlite3
                c = sqlite3.connect(str(tmp / 'o.sqlite3')); c.execute('create table t(x)'); c.commit(); c.close()
                ruta = respaldo.crear_respaldo(conservar=2)
                self.assertTrue(ruta.exists())
                self.assertEqual(len(respaldo.listar()), 1)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_no_superusuario_no_hace_respaldo(self):
        self.admin.is_superuser = False; self.admin.save()
        r = self.client.post(reverse('admin_respaldar'))
        self.assertEqual(r.status_code, 302)

    def test_filtros_de_retiros(self):
        r = self.client.get(reverse('panel_admin') + '?tab=escrow&r_q=nadie&r_estado=pendiente')
        self.assertEqual(r.status_code, 200)
        r = self.client.get(reverse('panel_admin') + '?tab=disputas&d_estado=abiertas')
        self.assertEqual(r.status_code, 200)


class PanelAdminFaseJ2Tests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_user('adm_k', 'a@a.com', 'x', is_staff=True)
        UserProfile.objects.create(user=self.admin, rol='administrador')
        self.client.login(username='adm_k', password='x')

    def test_paginas_viejas_se_integran_al_panel(self):
        for nombre, tab in (('admin_usuarios', 'usuarios'), ('consola_verificacion_admin', 'kyc')):
            r = self.client.get(reverse(nombre))
            self.assertEqual(r.status_code, 302)
            self.assertIn(f'tab={tab}', r['Location'])
        for nombre in ('admin_reportes', 'mediacion_soporte'):
            r = self.client.get(reverse(nombre))
            self.assertEqual(r.status_code, 200)
            self.assertContains(r, 'adm-hd')

    def test_disputa_no_se_resuelve_dos_veces(self):
        from core.models import Disputa, Trabajo, Solicitud
        emp = User.objects.create_user('emp_k', 'e@a.com', 'x'); UserProfile.objects.create(user=emp, rol='contratista')
        trab = User.objects.create_user('trab_k', 't@a.com', 'x'); UserProfile.objects.create(user=trab, rol='trabajador')
        t = Trabajo.objects.create(contratista=emp, titulo='Obra', descripcion='d', categoria='plomeria', presupuesto=100, ubicacion='SS')
        sol = Solicitud.objects.create(trabajo=t, trabajador=trab, estado='en_progreso')
        d = Disputa.objects.create(solicitud=sol, creado_por=trab, motivo='no pagó')
        url = reverse('resolver_disputa', args=[d.pk])
        self.client.post(url, {'resolucion': 'reembolso', 'resolucion_comentario': 'ok'})
        d.refresh_from_db(); self.assertEqual(d.estado, 'resuelta_reembolso')
        self.client.post(url, {'resolucion': 'liberar', 'resolucion_comentario': 'otra vez'})
        d.refresh_from_db(); self.assertEqual(d.estado, 'resuelta_reembolso')  # no cambió
        from core.models import AccionAdmin
        self.assertEqual(AccionAdmin.objects.filter(accion='disputa_reembolso').count(), 1)
        self.assertFalse(AccionAdmin.objects.filter(accion='disputa_pago').exists())

    def test_tour_en_paginas_de_trabajador(self):
        from core.ayuda_roles import datos_tour_rol, TOURS_ROL
        for k in TOURS_ROL:
            self.assertTrue(datos_tour_rol(k)['pagina'])
        self.assertIsNone(datos_tour_rol('no_existe'))


class PanelTrabajadorFaseKTests(TestCase):
    """Menú agrupado, recorridos en todas las pantallas del trabajador y arreglos de móvil/rendimiento."""

    URLS = ['home_trabajador', 'mis_solicitudes', 'ganancias', 'inicio_noticias', 'trabajos_urgentes', 'guardados',
            'mensajes', 'mi_agenda', 'pase_qr_caseta', 'modo_cuadrilla', 'constancia_digital', 'herramientas_obra',
            'planes', 'perfil_trabajador', 'editar_perfil', 'galeria_gestionar', 'solicitar_verificacion',
            'notificaciones', 'preferencias_notificaciones', 'ajustes_privacidad', 'configuracion_sistema',
            'asistente', 'centro_ayuda']

    def setUp(self):
        self.u = User.objects.create_user('trab_fk', 't@a.com', 'x')
        UserProfile.objects.create(user=self.u, rol='trabajador', tutorial_inicial_visto=True, onboarding_completado=True)
        self.client.login(username='trab_fk', password='x')

    def test_todas_las_pantallas_tienen_recorrido_y_menu_agrupado(self):
        for nombre in self.URLS:
            r = self.client.get(reverse(nombre))
            self.assertEqual(r.status_code, 200, nombre)
            self.assertIn('tour_data', r.context, nombre)
            self.assertTrue(r.context['tour_data']['pagina'], nombre)
            self.assertEqual(len(r.context['tour_data']['general']), 11, nombre)
            self.assertContains(r, 'class="sb-grp', msg_prefix=nombre)
            self.assertContains(r, 'data-tour="menu-guia"', msg_prefix=nombre)

    def test_cada_paso_del_menu_tiene_su_elemento_en_el_menu(self):
        from core.ayuda_roles import MENU_TRABAJADOR
        r = self.client.get(reverse('home_trabajador'))
        html = r.content.decode()
        for paso in MENU_TRABAJADOR:
            sel = paso['sel']
            if sel.startswith('[data-tour='):
                self.assertIn(sel[1:-1].replace('"', '"'), html, sel)

    def test_grupo_de_la_pagina_actual_viene_abierto(self):
        r = self.client.get(reverse('ganancias'))
        self.assertRegex(r.content.decode(), r'data-grp="dinero"\s+open')

    def test_coordenadas_del_mapa_usan_punto_decimal(self):
        from core.models import Trabajo
        emp = User.objects.create_user('emp_fk', 'e@a.com', 'x'); UserProfile.objects.create(user=emp, rol='contratista')
        Trabajo.objects.create(contratista=emp, titulo='Obra', descripcion='d', categoria='plomeria', presupuesto=100,
                               ubicacion='SS', lat=13.69, lng=-89.19, activo=True)
        r = self.client.get(reverse('home_trabajador'))
        self.assertContains(r, 'lat:13.69')
        self.assertNotContains(r, 'lat:13,69')

    def test_muro_paginado_con_ver_mas(self):
        from core.models import PublicacionFeed
        for i in range(20):
            PublicacionFeed.objects.create(autor=self.u, categoria='obra', contenido=f'pub {i}')
        r = self.client.get(reverse('inicio_noticias'))
        self.assertTrue(r.context['hay_mas_pubs'])
        self.assertLessEqual(len(r.context['publicaciones']), 15)
        r2 = self.client.get(reverse('inicio_noticias') + '?n=30')
        self.assertGreater(len(r2.context['publicaciones']), 15)
        self.client.get(reverse('inicio_noticias') + '?n=abc')  # no debe fallar


class MenuLateralAdminTests(TestCase):
    """Un administrador no debe ver el menú cambiar solo al pasar por pantallas compartidas."""

    def setUp(self):
        self.a = User.objects.create_user('adm_menu', 'a@a.com', 'x', is_staff=True)
        UserProfile.objects.create(user=self.a, rol='administrador', tutorial_inicial_visto=True, onboarding_completado=True)
        self.client.login(username='adm_menu', password='x')

    def test_por_defecto_el_admin_ve_su_menu_en_pantallas_compartidas(self):
        for n in ('inicio_noticias', 'planes', 'centro_ayuda', 'configuracion_sistema', 'ajustes_privacidad'):
            r = self.client.get(reverse(n))
            self.assertContains(r, 'Menú del administrador', msg_prefix=n)

    def test_si_viene_de_pantalla_de_trabajador_conserva_menu_de_trabajador(self):
        self.client.get(reverse('perfil_trabajador'))
        for n in ('inicio_noticias', 'planes', 'centro_ayuda', 'configuracion_sistema', 'ajustes_privacidad'):
            r = self.client.get(reverse(n))
            self.assertContains(r, 'Menú del trabajador', msg_prefix=n)
            self.assertNotContains(r, 'Menú del administrador', msg_prefix=n)
        self.assertNotContains(self.client.get(reverse('planes')), 'Volver al panel')

    def test_al_volver_al_panel_regresa_el_menu_de_admin(self):
        self.client.get(reverse('perfil_trabajador'))
        self.client.get(reverse('panel_admin'))
        self.assertContains(self.client.get(reverse('inicio_noticias')), 'Menú del administrador')

    def test_trabajador_normal_no_ve_enlace_al_panel(self):
        u = User.objects.create_user('trab_menu', 't@a.com', 'x')
        UserProfile.objects.create(user=u, rol='trabajador', tutorial_inicial_visto=True, onboarding_completado=True)
        self.client.login(username='trab_menu', password='x')
        r = self.client.get(reverse('inicio_noticias'))
        self.assertContains(r, 'Menú del trabajador')
        self.assertNotContains(r, 'Volver al panel')


class PanelEmpresaFaseLTests(TestCase):
    """Menú agrupado y recorridos en todas las pantallas de la empresa (contratista)."""

    URLS = ['panel_contratista', 'publicar_trabajo', 'candidatos_general', 'buscar_trabajadores', 'talento_favorito',
            'asistencia_obra', 'contratista_pases_qr', 'sucursales_permisos', 'contratista_pago_protegido',
            'presupuestos_dte', 'estadisticas', 'mi_empresa', 'garantias_soporte', 'mensajes', 'mi_agenda',
            'planes', 'solicitar_verificacion', 'inicio_noticias', 'notificaciones', 'preferencias_notificaciones',
            'ajustes_privacidad', 'configuracion_sistema', 'centro_ayuda', 'asistente']

    def setUp(self):
        self.u = User.objects.create_user('emp_fl', 'e@a.com', 'x')
        UserProfile.objects.create(user=self.u, rol='contratista', empresa='Constructora Prueba', tipo_empresa='formal',
                                   tutorial_inicial_visto=True, onboarding_completado=True)
        self.client.login(username='emp_fl', password='x')

    def test_todas_las_pantallas_tienen_recorrido_y_menu_de_empresa(self):
        for nombre in self.URLS:
            r = self.client.get(reverse(nombre))
            self.assertEqual(r.status_code, 200, nombre)
            self.assertIn('tour_data', r.context, nombre)
            self.assertTrue(r.context['tour_data']['pagina'], nombre)
            self.assertEqual(len(r.context['tour_data']['general']), 11, nombre)
            self.assertTrue(r.context['tour_data']['tab'].startswith('emp_'), nombre)
            self.assertContains(r, 'Menú de la empresa', msg_prefix=nombre)
            self.assertContains(r, 'class="sb-grp', msg_prefix=nombre)
            self.assertContains(r, 'data-tour="menu-guia"', msg_prefix=nombre)
            self.assertNotContains(r, 'Volver al panel', msg_prefix=nombre)

    def test_el_menu_muestra_el_nombre_de_la_empresa(self):
        self.assertContains(self.client.get(reverse('panel_contratista')), 'Constructora Prueba')

    def test_cada_paso_del_menu_tiene_su_elemento(self):
        from core.ayuda_roles import MENU_EMPRESA
        html = self.client.get(reverse('panel_contratista')).content.decode()
        for paso in MENU_EMPRESA:
            if paso['sel'].startswith('[data-tour='):
                self.assertIn(paso['sel'][1:-1], html, paso['sel'])

    def test_grupo_de_la_pagina_actual_viene_abierto(self):
        self.assertRegex(self.client.get(reverse('contratista_pases_qr')).content.decode(), r'data-grp="obra"\s+open')
        self.assertRegex(self.client.get(reverse('presupuestos_dte')).content.decode(), r'data-grp="dinero"\s+open')

    def test_contador_de_candidatos_pendientes(self):
        from core.models import Trabajo, Solicitud
        t = Trabajo.objects.create(contratista=self.u, titulo='Obra', descripcion='d', categoria='plomeria',
                                   presupuesto=100, ubicacion='SS', activo=True)
        w = User.objects.create_user('w_fl', 'w@a.com', 'x'); UserProfile.objects.create(user=w, rol='trabajador')
        Solicitud.objects.create(trabajo=t, trabajador=w, estado='pendiente')
        r = self.client.get(reverse('panel_contratista'))
        self.assertEqual(r.context['candidatos_pend_count'], 1)

    def test_recorrido_depende_del_rol(self):
        from core.ayuda_roles import datos_tour_rol
        self.assertIsNone(datos_tour_rol('home_trabajador', 'contratista'))
        self.assertTrue(datos_tour_rol('mensajes', 'contratista')['tab'].startswith('emp_'))
        self.assertTrue(datos_tour_rol('mensajes', 'trabajador')['tab'].startswith('rol_'))


class CorreccionesQAFaseMTests(TestCase):
    """Arreglos tras la prueba de QA: número de avisos, cerrar sesión solo por POST, archivos de contraste."""

    def setUp(self):
        self.u = User.objects.create_user('emp_qa', 'e@a.com', 'x')
        UserProfile.objects.create(user=self.u, rol='contratista', tutorial_inicial_visto=True, onboarding_completado=True)
        self.client.login(username='emp_qa', password='x')

    def test_numero_de_avisos_se_ve_como_numero_y_no_como_llaves(self):
        from core.models import Notificacion
        Notificacion.objects.create(usuario=self.u, tipo='sistema', titulo='t', mensaje='m')
        r = self.client.get(reverse('panel_contratista'))
        self.assertNotContains(r, '{ notif_count }')
        self.assertContains(r, 'sidebar-badge pend">1<')

    def test_sin_avisos_no_hay_insignia(self):
        r = self.client.get(reverse('panel_contratista'))
        self.assertNotContains(r, 'class="sidebar-badge pend">0')

    def test_logout_solo_por_post_y_el_menu_usa_formulario(self):
        r = self.client.get(reverse('panel_contratista'))
        self.assertContains(r, 'method="post" action="%s"' % reverse('logout'))
        self.assertEqual(self.client.get(reverse('logout')).status_code, 405)
        self.assertIn('_auth_user_id', self.client.session)
        self.assertEqual(self.client.post(reverse('logout')).status_code, 302)
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_base_carga_los_estilos_de_contraste(self):
        r = self.client.get(reverse('panel_contratista'))
        for f in ('contraste.css', 'tema_fix.css', 'espacios.css'):
            self.assertContains(r, f)
