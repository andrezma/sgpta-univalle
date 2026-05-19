import logging
import subprocess
from datetime import date, timedelta
from pathlib import Path

logger = logging.getLogger(__name__)


def check_contract_alerts():
    """Cron diario 6AM: genera AlertaContrato para contratos que vencen en ≤90 días."""
    from apps.vendor.models import Contrato, AlertaContrato, SeveridadAlerta, EstadoContrato

    today = date.today()
    contratos = Contrato.objects.filter(
        estado=EstadoContrato.ACTIVO,
        vigencia_hasta__range=(today, today + timedelta(days=90)),
    ).select_related("proveedor")

    created = 0
    for contrato in contratos:
        dias = (contrato.vigencia_hasta - today).days
        if dias <= 30:
            severidad = SeveridadAlerta.ALTA
        elif dias <= 60:
            severidad = SeveridadAlerta.MEDIA
        else:
            severidad = SeveridadAlerta.BAJA

        alerta, new = AlertaContrato.objects.get_or_create(
            contrato=contrato,
            notificado=False,
            defaults={"dias_restantes": dias, "severidad": severidad},
        )
        if new:
            created += 1

    logger.info("Alertas de contratos generadas: %d", created)


def update_sistemas_criticos():
    """Recalcula es_critico_calculado para todos los sistemas (RF-25: ≥10 procedimientos)."""
    from apps.system.models import Sistema

    updated = 0
    for sistema in Sistema.objects.all():
        count = sistema.procedimientos.count()
        nuevo_valor = count >= 10
        if sistema.es_critico_calculado != nuevo_valor:
            Sistema.objects.filter(pk=sistema.pk).update(es_critico_calculado=nuevo_valor)
            updated += 1

    logger.info("Sistemas críticos recalculados: %d cambios", updated)


def backup_database():
    """Cron 2AM: pg_dump a BACKUP_DIR."""
    from django.conf import settings

    backup_dir = Path(settings.BACKUP_DIR)
    backup_dir.mkdir(parents=True, exist_ok=True)
    filename = backup_dir / f"sgpta_{date.today().isoformat()}.sql.gz"

    db = settings.DATABASES["default"]
    cmd = [
        "pg_dump",
        f"--host={db['HOST']}",
        f"--port={db['PORT']}",
        f"--username={db['USER']}",
        f"--dbname={db['NAME']}",
        "--format=custom",
        f"--file={filename}",
    ]
    env = {"PGPASSWORD": db["PASSWORD"]}
    result = subprocess.run(cmd, env={**__import__("os").environ, **env}, capture_output=True)

    if result.returncode == 0:
        logger.info("Backup completado: %s", filename)
    else:
        logger.error("Backup fallido: %s", result.stderr.decode())
