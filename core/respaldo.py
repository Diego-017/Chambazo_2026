"""Respaldo de la base de datos SQLite: copia consistente con fecha y rotación automática."""
import sqlite3
from datetime import datetime
from pathlib import Path
from django.conf import settings


def carpeta():
    d = Path(settings.BASE_DIR) / 'backups'
    d.mkdir(exist_ok=True)
    return d


def crear_respaldo(conservar=14):
    """Copia la base con la API de respaldo de SQLite (segura aunque el sitio esté en uso).
    Devuelve la ruta del archivo. Conserva solo los `conservar` más recientes."""
    origen = Path(settings.DATABASES['default']['NAME'])
    destino = carpeta() / f'db_{datetime.now():%Y-%m-%d_%H%M%S}.sqlite3'
    a = sqlite3.connect(str(origen))
    b = sqlite3.connect(str(destino))
    try:
        a.backup(b)
    finally:
        b.close()
        a.close()
    for viejo in sorted(carpeta().glob('db_*.sqlite3'))[:-conservar]:
        viejo.unlink()
    return destino


def listar(n=5):
    arch = sorted(carpeta().glob('db_*.sqlite3'), reverse=True)[:n]
    return [{'nombre': f.name, 'mb': round(f.stat().st_size / 1048576, 2),
             'fecha': datetime.fromtimestamp(f.stat().st_mtime)} for f in arch]
