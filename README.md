<p align="center">
<img width="1600" height="260" alt="chambazo-2026-titulo" src="https://github.com/user-attachments/assets/37c1f25b-c7c8-4e8c-982f-2e12edadf38b" />
</p>

<p align="center">
 <img width="760" alt="collage-panel-empleado-chambazo" src="https://github.com/user-attachments/assets/f3e5e3c3-4721-4f59-95c6-0e076fb8132b" />
  </p>
<p align="center">
  <img width="760" alt="collage-panel-empleado-chambazo" src="https://github.com/user-attachments/assets/2c217de3-14de-410d-92be-effe241369ad" />
</p>

<p align="center">
  <img width="760" alt="collage-panel-contratista-chambazo" src="https://github.com/user-attachments/assets/abc5f743-eb75-4514-a6a3-84eb21617883" />
</p>

<p align="center">
  <img width="760" alt="collage-panel-administrador-chambazo" src="https://github.com/user-attachments/assets/b5e49408-e518-4da9-b208-67463ff79b49" />
</p>


<p align="center">
  <img src="static/img/chambazo-logo.png" alt="Chambazo Logo" width="240" style="border-radius: 18px; box-shadow: 0 10px 25px rgba(31,163,90,0.25);">
</p>

## Sistema Integral de Empleo | Geolocalización Laboral  | Contratación Rapida y Segura!
<p align="center">
  <strong> Inteligencia asistida | Diseño Responsivo | Pagos Protegidos al Servicio </strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Calidad-ISO%209001%3A2015-0D9488?style=for-the-badge&logo=checkmarx&logoColor=white" alt="ISO 9001">
  <img src="https://img.shields.io/badge/Seguridad-ISO%2FIEC%2027001-2563EB?style=for-the-badge&logo=springsecurity&logoColor=white" alt="ISO 27001">
  <img src="https://img.shields.io/badge/Backend-Django%204.2%20LTS-1FA35A?style=for-the-badge&logo=django&logoColor=white" alt="Django">
  <img src="https://img.shields.io/badge/Responsive-Mobile%20%7C%20Tablet%20%7C%204K%20TV-7C3AED?style=for-the-badge&logo=bootstrap&logoColor=white" alt="Multi-Device">
</p>

---

##  Visión del Sistema y Propuesta de Valor

**Chambazo** es una plataforma tecnológica de grado empresarial (B2B / B2C / P2P) diseñada para transformar e innovar el mercado laboral, técnico y de oficios en El Salvador. Nace con la misión de erradicar la informalidad laboral, conectar de forma transparente a trabajadores con contratistas y hogares, y garantizar la seguridad física y financiera de cada servicio prestado mediante tecnologías web de última generación.

El ecosistema centraliza la publicación de ofertas laborales georreferenciadas, el filtrado inteligente por compatibilidad de habilidades, el cálculo salarial dinámico ajustado a la realidad económica salvadoreña, la verificación oficial de identidad mediante **DUI**, la custodia de pagos con el sistema **Chambazo Escrow**, y la asistencia en tiempo real mediante un **Chatbot IA con motor de reglas en vivo**.

El sistema opera bajo un modelo estructurado multi-rol:

$$\text{Trabajador / Profesional} \longrightarrow \text{Contratista / Empresa} \longrightarrow \text{Administrador / Mediación de Disputas}$$

garantizando trazabilidad absoluta, auditoría de transacciones, protección de fondos y disponibilidad ininterrumpida tanto en computadoras de escritorio como en smartphones, tablets y pantallas de gran formato (Smart TVs / 4K).

---

## Certificaciones y Apego a Estándares ISO

Para asegurar la confiabilidad, resiliencia y cumplimiento legal del proyecto, **Chambazo** ha sido diseñado bajo los lineamientos de las principales normas internacionales de ingeniería de software:

* **🛡️ ISO/IEC 27001 (Seguridad de la Información):** Blindaje en el almacenamiento de credenciales mediante algoritmos criptográficos robustos (PBKDF2/Argon2), mitigación integral de ataques OWASP (CSRF, XSS, Inyección SQL mediante Django ORM) y protección de datos sensibles como números de DUI y comprobantes de pago.
* **⚙️ ISO 9001:2015 (Gestión de Calidad en Procesos):** Estandarización de los flujos de postulación, contratación, confirmación de entregables y resolución de mediaciones entre contratistas y empleados.
* **💻 ISO/IEC 25010 (Calidad del Producto Software):** Cumplimiento estricto de métricas de usabilidad (accesibilidad responsiva multi-pantalla), confiabilidad (29 pruebas unitarias y de integración pasando al 100%), eficiencia de rendimiento y compatibilidad sin dependencias de APIs externas bloqueantes.
* **🇸🇻 Apego Normativo Salvadoreño:** Alineación con los principios de la Ley de Firma Electrónica, Ley de Protección al Consumidor y buenas prácticas de intermediación digital en El Salvador.

---

##  Stack Tecnológico del Sistema.

| Capa Tecnológica | Tecnologías y Herramientas Utilizadas |
| :--- | :--- |
| **Backend Core** | **Python 3.12**, **Django 4.2 LTS**, Arquitectura MVC/MVT, Django ORM, Sistema de Autenticación personalizado por roles, Middleware de Seguridad, Sessions y CSRF Protection. |
| **Frontend & UI/UX** | **HTML5 Semántico**, **CSS3 Avanzado** (Variables Custom Tokens, Glassmorphism, Gradientes de Alto Impacto, Keyframe Animations), **Bootstrap 5.3**, Bootstrap Icons, SweetAlert2. |
| **Motor GIS & Cartografía** | **Leaflet 1.9.4**, Mosaicos Oficiales **Esri World Street Map** y **Esri World Imagery** (`server.arcgisonline.com`) con cero bloqueos 403 y sin marcas de agua. Marcadores interactivos para los 14 departamentos de El Salvador y georreferenciación de vacantes con radios de cobertura. |
| **Base de Datos & Almacenamiento** | **SQLite 3** (Entorno de desarrollo ágil y testing) con compatibilidad nativa para migración inmediata a **PostgreSQL 15+** en producción. Django Migrations para versionado del esquema. |
| **Inteligencia Asistiva & Chatbot** | **Motor de Reglas IA en Python (Server-Side)**: Asistente virtual conectado a la base de datos en tiempo real que analiza vacantes mejor pagadas, % de completitud de perfiles, métricas de actividad y cálculo de compatibilidad de habilidades. |
| **Gamificación & Finanzas** | **Calculadora Inteligente de Ingresos** por oficio salvadoreño (Electricidad, Fontanería, Carpintería, etc.), Sistema de Logros y Niveles (Bronce, Plata, Oro, Pro), Gráficos de barras de ganancias semanales. |
| **Resiliencia & Multi-Dispositivo** | Diseño 100% Responsivo adaptado para Móviles (`<640px`), Tablets (`641-1024px`), Laptops (`1025-1440px`) y Pantallas Ultra-Wide / Smart TVs (`>1441px`). Despliegue estático desacoplado en **GitHub Pages**. |

---

## Estructura y Orden Lógico del Repositorio

El código fuente se encuentra organizado bajo principios de Clean Architecture y modularidad de Django:

```text
Chambazo_2026/
├── .env.example                       # Plantilla de variables de entorno (SECRET_KEY, DEBUG, etc.)
├── .gitignore                         # Reglas de exclusión de archivos temporales y entornos virtuales
├── .nojekyll                          # Habilitador de rutas estáticas limpias en GitHub Pages
├── DOCUMENTO_PARCIAL_2_SPRINT_3.md    # Memoria técnica oficial y documentación del Sprint
├── README.md                          # Documentación maestra y especificación técnica del sistema
├── db.sqlite3                         # Base de datos relacional preconfigurada con datos demo
├── index.html                         # Landing Page estática optimizada para despliegue en GitHub Pages
├── manage.py                          # Administrador principal de comandos de Django
├── requirements.txt                   # Especificación de dependencias de Python y versiones fijadas
├── sonar-project.properties           # Configuración para auditorías de calidad de código con SonarQube
│
├── chambazo/                          # Núcleo de configuración del proyecto Django
│   ├── __init__.py                    # Inicializador de módulo de Python
│   ├── asgi.py                        # Punto de entrada para servidores ASGI asíncronos
│   ├── settings.py                    # Configuración global (Apps, Middleware, DB, Auth, Templates)
│   ├── urls.py                        # Enrutador principal de endpoints y despacho de vistas
│   └── wsgi.py                        # Punto de entrada WSGI para servidores web estándar
│
├── core/                              # Aplicación central de lógica de negocio y presentación
│   ├── admin.py                       # Configuración avanzada del panel de administración Django
│   ├── api_views.py                   # Controladores de endpoints REST para datos dinámicos
│   ├── apps.py                        # Configuración y metadatos de la aplicación Core
│   ├── context_processors.py          # Variables globales inyectadas en todas las plantillas
│   ├── email_utils.py                 # Servicio de despacho de notificaciones y alertas por correo
│   ├── forms.py                       # Formularios validados (Registro, Perfiles, Publicación)
│   ├── models.py                      # Modelos ORM relacionales (Usuarios, Trabajos, Solicitudes, Pagos)
│   ├── pdf_utils.py                   # Generación de contratos y reportes descargables en PDF
│   ├── serializers.py                 # Serializadores de datos JSON para consumo de APIs
│   ├── tests.py                       # Suite de 29 pruebas unitarias y de integración automatizadas
│   ├── views.py                       # Controladores de vistas (Trabajador, Contratista, Chatbot, Mapas)
│   │
│   ├── migrations/                    # Historial de migraciones del esquema de base de datos
│   │   ├── 0001_initial.py            # Esquema base de usuarios, perfiles y vacantes
│   │   └── ...                        # Migraciones incrementales de campos y relaciones
│   │
│   ├── static/                        # Recursos estáticos locales de la aplicación Core
│   │   ├── css/                       # Hojas de estilo personalizadas (chambazo.css, tokens)
│   │   ├── js/                        # Scripts JavaScript para interactividad frontend y mapas
│   │   └── img/                       # Ilustraciones, avatares y logotipos oficiales
│   │
│   └── templates/core/                # Vistas y plantillas HTML con motor de renderizado Django
│       ├── base.html                  # Plantilla maestra con navbar, modales y scripts globales
│       ├── landing.html               # Landing page completa con mapa interactivo y calculadora
│       ├── home_trabajador.html       # Dashboard del trabajador con mapa de vacantes y solicitudes
│       ├── panel_contratista.html     # Dashboard del contratista con gestión de vacantes y postulantes
│       ├── publicar_trabajo.html      # Formulario con georreferenciación en mapa Leaflet/Esri
│       ├── trabajo_detalle.html       # Detalle de vacante con mapa de ubicación y compatibilidad
│       ├── aplicar_trabajo.html       # Flujo de postulación rápida y propuesta de tarifa
│       ├── chat_asistente.html        # Interfaz de conversación con el Chatbot IA de Chambazo
│       ├── buscar_trabajadores.html   # Directorio de perfiles certificados con filtros por oficio
│       ├── ganancias.html             # Gráficos analíticos de ingresos y facturación acumulada
│       ├── terminos.html              # Términos y condiciones legales con aceptación formal
│       └── ...                        # Plantillas de autenticación (Login, Registro en 3 pasos)
│
├── docs/                              # Directorio de documentación y mirror para GitHub Pages
│   ├── .nojekyll                      # Prevención de procesamiento de Jekyll en GitHub Pages
│   └── index.html                     # Copia estática para publicación en docs/
│
└── media/                             # Directorio de almacenamiento de archivos multimedia dinámicos
    ├── perfil_fotos/                  # Fotografías de perfil y avatares subidos por usuarios
    └── comprobantes/                  # Comprobantes de trabajo y evidencias de entrega
```

---

##  Fases y Etapas de Desarrollo e Implementación

El proyecto se estructuró en cuatro etapas secuenciales de ingeniería:

```mermaid
flowchart LR
    A["Etapa 1<br/>Arquitectura Base & Modelos"] --> B["Etapa 2<br/>Motor GIS Esri & Vacantes"]
    B --> C["Etapa 3<br/>IA Asistente & Gamificación"]
    C --> D["Etapa 4<br/>Blindaje 4K, 29 Tests & Deploy"]
```

* **🧱 Etapa 1: Arquitectura Base, Modelo Relacional y Control de Acceso por Roles**
  * Definición del modelo relacional en `core/models.py`: modelo de usuario extendido (`Perfil`), `Trabajo`, `Solicitud`, `Notificacion`, `Mensaje`, `Resena` y `Logro`.
  * Implementación del flujo de registro en 3 pasos diferenciado por rol (`Trabajador` vs `Contratista/Empresa`).
  * Mecanismo de recuperación de contraseña con token temporal de seguridad (expiración de 2 horas).

* **🗺️ Etapa 2: Motor GIS Geoespacial de El Salvador y Plataforma de Vacantes**
  * Integración de **Leaflet 1.9.4** con mosaicos de **Esri World Street Map** y **Esri World Imagery**, eliminando bloqueos 403 y marcas de agua.
  * Georreferenciación de vacantes en los 14 departamentos de El Salvador con pines interactivos, radios de cobertura y fly-to animations.
  * Buscador avanzado con filtros combinados: oficio/categoría, departamento, rango salarial y modalidad urgente.

* **🤖 Etapa 3: Inteligencia Asistiva, Calculadora de Salarios y Gamificación**
  * Desarrollo del **Chatbot IA Chambazo (Server-side)**: motor de consultas en tiempo real conectado al ORM para recomendaciones de trabajo y asesoría laboral.
  * **Calculadora Inteligente de Ingresos**: herramienta interactiva para estimar ganancias mensuales por oficio, horas semanales y plus por DUI verificado.
  * Sistema de gamificación con insignias, puntos y niveles de confiabilidad para incentivar perfiles completos.

* **🛡️ Etapa 4: Optimización Multi-Dispositivo, Blindaje de Errores y Testing Automatizado**
  * Adaptabilidad completa para Smartphones, Tablets, Computadoras y Pantallas 4K / Smart TVs.
  * Creación y validación de la suite de pruebas unitarias y de integración: **29/29 tests pasando satisfactoriamente**.
  * Pipeline de compilación y despliegue estático continuo para **GitHub Pages** con modal de autenticación auténtico.

---

## 📖 Guía de Instalación y Ejecución del Sistema

### 1. Requisitos Previos

* **Python 3.10 o superior** (Recomendado Python 3.12).
* **Git** instalado en tu sistema.
* Navegador web moderno (Google Chrome, Mozilla Firefox, Microsoft Edge, Safari).

### 2. Ejecución Rápida en Local (Recomendada)

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/Diego-017/Chambazo-2026-Sprint-2.git
   cd Chambazo-2026-Sprint-2
   ```

2. **Crear y activar un entorno virtual (Opcional pero recomendado):**
   ```bash
   # En Windows:
   python -m venv env
   env\Scripts\activate

   # En Linux / macOS:
   python3 -m venv env
   source env/bin/activate
   ```

3. **Instalar dependencias requeridas:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Aplicar las migraciones a la base de datos:**
   ```bash
   python manage.py migrate
   ```

5. **Iniciar el servidor de desarrollo:**
   ```bash
   python manage.py runserver
   ```

6. **Abrir en el navegador:**
   Accede a [http://127.0.0.1:8000/](http://127.0.0.1:8000/) para explorar la plataforma en vivo.

---

### 3. Cuentas Demo Preconfiguradas

Para facilitar la evaluación de los diferentes roles y paneles del sistema, la base de datos incluye los siguientes usuarios de demostración:

| Rol de Usuario | Correo Electrónico | Contraseña | Panel Asignado |
| :--- | :--- | :--- | :--- |
| **Trabajador** | `carlos@gmail.com` | `demo1234` | Portal de Búsqueda, Solicitudes y Ganancias |
| **Trabajadora** | `ana@gmail.com` | `demo1234` | Portal de Búsqueda, Solicitudes y Ganancias |
| **Contratista** | `empresa@constructora.com` | `demo1234` | Panel Empresarial, Publicación y Candidatos |
| **Contratista** | `juan@perez.com` | `demo1234` | Panel Empresarial, Publicación y Candidatos |
| **Administrador** | `admin@chambazo.com` | `admin123` | Django Admin y Mediación de Soporte |
| **Empleado** | `dm1018405@gmail.com` | `123456` | Panel Empleado  |
| **Contratista / Empresa** | `martin0912xd@gmail.com` | `123456` | Panel Contratista / Empresa |


> [!TIP]
> Puedes acceder directamente al panel administrativo oficial de Django en [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) utilizando las credenciales de Administrador.

---

### 4. Ejecución de la Suite de Pruebas Automatizadas

El proyecto cuenta con una cobertura integral de pruebas automatizadas que validan modelos, vistas, flujos de autenticación, seguridad de roles y despacho de mapas:

```bash
python manage.py test core
```

**Resultado verificado:**
```text
Creating test database for alias 'default'...
.............................
----------------------------------------------------------------------
Ran 29 tests in 192.287s

OK
Destroying test database for alias 'default'...
```

---

### 5. Demostración en GitHub Pages

Para visualización rápida de la Landing Page sin necesidad de levantar un servidor local de Python, el proyecto cuenta con un despliegue estático optimizado en la raíz del repositorio (`index.html`) y en la carpeta `docs/`:

*  **URL de Despliegue en GitHub Pages:** [https://diego-017.github.io/Chambazo-2026-Sprint-2/](https://diego-017.github.io/Chambazo-2026-Sprint-2/)

---

##  Equipo de Desarrollo y Créditos

Proyecto académico y técnico desarrollado con los más altos estándares de calidad para la cátedra de Ingeniería de Software / Programación Web en El Salvador.

* **Organización:** Equipo de Desarrollo Chambazo 2026
* **Repositorio Oficial:** [https://github.com/Diego-017/Chambazo-2026-Sprint-2](https://github.com/Diego-017/Chambazo-2026-Sprint-2)
* **Licencia:** MIT License - Código abierto para fines académicos y de desarrollo tecnológico comunitario.

---
---

<h3 align="center">👥 Nuestro Equipo</h3>
<h3 align="center">Martes, 1 Diciembre ciclo VI Ingeniería de Software</h3>


<p align="center">
  <img width="760" alt="Equipo Chambazo 2026" src="https://github.com/user-attachments/assets/a012bbb2-2f3c-4296-b18a-a810931971b0" />
</p>

<p align="center">
  <sub>Equipo creador de <strong>Chambazo 2026</strong> • El Salvador.</sub>
</p>

<p align="center">
  <strong>© 2026 Chambazo El Salvador · Impulsando el futuro laboral del país 🇸🇻</strong>
</p>
