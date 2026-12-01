"""Cifras y gráficas del Centro de control del administrador.

Todo se calcula con pocas consultas agregadas y las gráficas se dibujan como SVG
desde el servidor (sin librerías externas, funcionan sin internet y cargan rápido).
"""
from datetime import timedelta
from decimal import Decimal

from django.contrib.auth.models import User
from django.db.models import Count, Q, Sum
from django.db.models.functions import TruncDate, TruncMonth
from django.utils import timezone

from .models import CATEGORY_CHOICES, Solicitud, TransaccionEscrow, Trabajo

PERIODOS = (7, 30, 90)
MESES = ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic']


def _periodo(valor):
    try:
        v = int(valor)
    except (TypeError, ValueError):
        return 30
    return v if v in PERIODOS else 30


def _delta(actual, anterior):
    """Cambio contra el periodo anterior: texto, tono y flecha."""
    actual, anterior = float(actual), float(anterior)
    if anterior == 0:
        return {'texto': 'Nuevo' if actual > 0 else 'Sin cambios', 'tono': 'up' if actual > 0 else 'flat', 'icono': 'bi-arrow-up-right' if actual > 0 else 'bi-dash'}
    pct = round((actual - anterior) / anterior * 100)
    if pct == 0:
        return {'texto': '0%', 'tono': 'flat', 'icono': 'bi-dash'}
    return {'texto': f'{abs(pct)}%', 'tono': 'up' if pct > 0 else 'down', 'icono': 'bi-arrow-up-right' if pct > 0 else 'bi-arrow-down-right'}


def _escala(maximo):
    """Tope 'redondo' para el eje vertical."""
    if maximo <= 0:
        return 1
    for paso in (4, 8, 12, 20, 40, 80, 120, 200, 400, 800, 1200, 2000, 4000, 8000, 12000, 20000, 40000, 80000, 120000, 200000):
        if maximo <= paso:
            return paso
    return int(maximo) + 1


def _fmt(n):
    n = float(n)
    return f'{n:,.0f}'.replace(',', ' ') if n == int(n) else f'{n:,.2f}'


def _spark(valores, w=120, h=32):
    if not valores or max(valores) == 0:
        return ''
    tope = max(valores)
    n = len(valores)
    pts = []
    for i, v in enumerate(valores):
        x = i * (w / (n - 1)) if n > 1 else 0
        y = h - 3 - (v / tope) * (h - 6)
        pts.append(f'{x:.1f},{y:.1f}')
    return ' '.join(pts)


def _lineas(dias_lista, series, w=800, h=270):
    """series: [{'nombre','clase','valores'}] -> datos listos para pintar en SVG."""
    izq, der, arr, aba = 34, 8, 10, 24
    ancho, alto = w - izq - der, h - arr - aba
    tope = _escala(max([max(s['valores']) for s in series] + [0]))
    n = len(dias_lista)
    paso = ancho / (n - 1) if n > 1 else 0

    def px(i):
        return izq + i * paso

    def py(v):
        return arr + alto - (v / tope) * alto

    grid = [{'y': round(py(tope * k / 4), 1), 'texto': _fmt(tope * k / 4)} for k in range(5)]
    out = []
    for s in series:
        pts = [f'{px(i):.1f},{py(v):.1f}' for i, v in enumerate(s['valores'])]
        area = f'M{px(0):.1f},{py(0):.1f} L' + ' L'.join(pts) + f' L{px(n - 1):.1f},{py(0):.1f} Z'
        out.append({'nombre': s['nombre'], 'clase': s['clase'], 'puntos': ' '.join(pts), 'area': area,
                    'total': int(sum(s['valores']))})
    cada = max(1, n // 6)
    etiquetas = [{'x': round(px(i), 1), 'fin': i == n - 1, 'texto': f'{d.day} {MESES[d.month - 1]}'} for i, d in enumerate(dias_lista) if i % cada == 0 or i == n - 1]
    # Zonas para los globos de ayuda (uno por día)
    ancho_zona = max(paso, 6)
    zonas = []
    for i, d in enumerate(dias_lista):
        det = ' · '.join(f"{s['nombre']}: {int(s['valores'][i])}" for s in series)
        zonas.append({'x': round(px(i) - ancho_zona / 2, 1), 'w': round(ancho_zona, 1), 'texto': f'{d.day} {MESES[d.month - 1]} — {det}'})
    hay = any(sum(s['valores']) for s in series)
    return {'w': w, 'h': h, 'izq': izq, 'der': w - der, 'base': arr + alto, 'grid': grid, 'series': out,
            'etiquetas': etiquetas, 'zonas': zonas, 'alto': alto, 'hay': hay}


def _barras_mes(meses, valores, w=420, h=250):
    izq, der, arr, aba = 44, 8, 18, 24
    ancho, alto = w - izq - der, h - arr - aba
    tope = _escala(max(valores + [0]))
    n = len(meses)
    cel = ancho / n
    bw = min(46, cel * 0.55)
    grid = [{'y': round(arr + alto - alto * k / 4, 1), 'texto': '$' + _fmt(tope * k / 4)} for k in range(5)]
    barras = []
    for i, (m, v) in enumerate(zip(meses, valores)):
        bh = (v / tope) * alto
        barras.append({'x': round(izq + i * cel + (cel - bw) / 2, 1), 'y': round(arr + alto - bh, 1), 'w': round(bw, 1),
                       'h': round(bh, 1), 'cx': round(izq + i * cel + cel / 2, 1), 'mes': m, 'valor': f'${_fmt(v)}'})
    return {'w': w, 'h': h, 'izq': izq, 'der': w - der, 'base': arr + alto, 'grid': grid, 'barras': barras, 'hay': any(valores)}


def dashboard(valor_dias=30):
    dias = _periodo(valor_dias)
    ahora = timezone.now()
    hoy = timezone.localdate()
    ini = ahora - timedelta(days=dias)
    ini_prev = ini - timedelta(days=dias)
    dias_lista = [hoy - timedelta(days=dias - 1 - i) for i in range(dias)]
    primero = dias_lista[0]

    # ── Cifras del periodo y del anterior (una consulta por tabla) ──────────
    u = User.objects.aggregate(a=Count('id', filter=Q(date_joined__gte=ini)),
                               b=Count('id', filter=Q(date_joined__gte=ini_prev, date_joined__lt=ini)))
    t = Trabajo.objects.aggregate(a=Count('id', filter=Q(creado__gte=ini)),
                                  b=Count('id', filter=Q(creado__gte=ini_prev, creado__lt=ini)))
    s = Solicitud.objects.aggregate(a=Count('id', filter=Q(creado__gte=ini)),
                                    b=Count('id', filter=Q(creado__gte=ini_prev, creado__lt=ini)))
    liberado = TransaccionEscrow.objects.filter(estado='liberado')
    d = liberado.aggregate(a=Sum('monto', filter=Q(actualizado__gte=ini)),
                           b=Sum('monto', filter=Q(actualizado__gte=ini_prev, actualizado__lt=ini)))
    d_a, d_b = d['a'] or Decimal('0'), d['b'] or Decimal('0')

    # ── Series diarias ──────────────────────────────────────────────────────
    def por_dia(qs, campo, suma=None):
        filas = qs.filter(**{f'{campo}__date__gte': primero}).annotate(dia=TruncDate(campo)).values('dia')
        filas = filas.annotate(n=Sum(suma) if suma else Count('id')).values_list('dia', 'n')
        mapa = {dia: float(n or 0) for dia, n in filas}
        return [mapa.get(x, 0) for x in dias_lista]

    s_users = por_dia(User.objects.all(), 'date_joined')
    s_ofertas = por_dia(Trabajo.objects.all(), 'creado')
    s_postul = por_dia(Solicitud.objects.all(), 'creado')
    s_dinero = por_dia(liberado, 'actualizado', 'monto')

    kpis = [
        {'etiqueta': 'Usuarios nuevos', 'icono': 'bi-person-plus', 'valor': u['a'], 'delta': _delta(u['a'], u['b']), 'spark': _spark(s_users)},
        {'etiqueta': 'Ofertas publicadas', 'icono': 'bi-briefcase', 'valor': t['a'], 'delta': _delta(t['a'], t['b']), 'spark': _spark(s_ofertas)},
        {'etiqueta': 'Postulaciones', 'icono': 'bi-send', 'valor': s['a'], 'delta': _delta(s['a'], s['b']), 'spark': _spark(s_postul)},
        {'etiqueta': 'Dinero liberado', 'icono': 'bi-cash-coin', 'valor': f'${_fmt(d_a)}', 'delta': _delta(d_a, d_b), 'spark': _spark(s_dinero)},
    ]

    # ── Dinero liberado por mes (últimos 6) ─────────────────────────────────
    y, m = hoy.year, hoy.month
    meses = []
    for _ in range(6):
        meses.append((y, m))
        m -= 1
        if m == 0:
            y, m = y - 1, 12
    meses.reverse()
    desde = hoy.replace(year=meses[0][0], month=meses[0][1], day=1)
    por_mes = {(f['mes'].year, f['mes'].month): float(f['t'] or 0)
               for f in liberado.filter(actualizado__date__gte=desde).annotate(mes=TruncMonth('actualizado'))
               .values('mes').annotate(t=Sum('monto')).values('mes', 't')}
    barras = _barras_mes([MESES[mm - 1] for _, mm in meses], [por_mes.get(k, 0) for k in meses])

    # ── Ofertas activas por categoría (top 6) ───────────────────────────────
    nombres = dict(CATEGORY_CHOICES)
    cats = list(Trabajo.objects.filter(activo=True).values('categoria').annotate(n=Count('id')).order_by('-n')[:6])
    tope_cat = max([c['n'] for c in cats] + [1])
    categorias = [{'nombre': nombres.get(c['categoria'], c['categoria'].capitalize()), 'n': c['n'], 'pct': round(c['n'] / tope_cat * 100)} for c in cats]

    # ── Postulaciones por estado ────────────────────────────────────────────
    etiquetas = dict(Solicitud.STATUS_CHOICES)
    cuenta = {r['estado']: r['n'] for r in Solicitud.objects.values('estado').annotate(n=Count('id'))}
    total_sol = sum(cuenta.values())
    estados = [{'nombre': etiquetas[k], 'n': cuenta.get(k, 0), 'color': None, 'pct': round(cuenta.get(k, 0) / total_sol * 100) if total_sol else 0, 'clave': k}
               for k, _ in Solicitud.STATUS_CHOICES if cuenta.get(k, 0)]

    colores = {'pendiente': '#f59e0b', 'en_revision': '#a78bfa', 'aceptado': '#38bdf8', 'rechazado': '#ef4444',
               'contratado': '#1FA35A', 'en_progreso': '#0ea5e9', 'completado': '#15803d'}
    acum, trozos = 0.0, []
    for e in estados:
        fin = acum + (e['n'] / total_sol * 360 if total_sol else 0)
        trozos.append(f"{colores[e['clave']]} {acum:.1f}deg {fin:.1f}deg")
        acum = fin
    donut = 'conic-gradient(' + ', '.join(trozos) + ')' if trozos else ''

    return {
        'dash_donut': donut,
        'dash_dias': dias, 'dash_periodos': PERIODOS, 'dash_kpis': kpis,
        'dash_actividad': _lineas(dias_lista, [
            {'nombre': 'Postulaciones', 'clase': 's1', 'valores': s_postul},
            {'nombre': 'Usuarios nuevos', 'clase': 's2', 'valores': s_users},
        ]),
        'dash_dinero_meses': barras, 'dash_categorias': categorias,
        'dash_estados': estados, 'dash_total_sol': total_sol,
    }
