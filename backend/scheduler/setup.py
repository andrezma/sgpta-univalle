import logging
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger

logger = logging.getLogger(__name__)
_scheduler = None


def start():
    global _scheduler
    if _scheduler and _scheduler.running:
        return

    from scheduler.jobs import check_contract_alerts, update_sistemas_criticos, backup_database

    _scheduler = BackgroundScheduler(timezone="America/Bogota")

    _scheduler.add_job(
        check_contract_alerts,
        CronTrigger(hour=6, minute=0),
        id="check_contract_alerts",
        replace_existing=True,
    )
    _scheduler.add_job(
        update_sistemas_criticos,
        CronTrigger(hour=6, minute=10),
        id="update_sistemas_criticos",
        replace_existing=True,
    )
    _scheduler.add_job(
        backup_database,
        CronTrigger(hour=2, minute=0),
        id="backup_database",
        replace_existing=True,
    )

    _scheduler.start()
    logger.info("APScheduler iniciado.")


def stop():
    global _scheduler
    if _scheduler and _scheduler.running:
        _scheduler.shutdown()
        logger.info("APScheduler detenido.")
