from django.db.models.signals import m2m_changed
from django.dispatch import receiver


@receiver(m2m_changed, sender="system.ProcedimientoSistema")
def update_es_critico_calculado(sender, instance, action, **kwargs):
    if action in ("post_add", "post_remove", "post_clear"):
        count = instance.procedimientos.count()
        nuevo = count >= 10
        if instance.es_critico_calculado != nuevo:
            type(instance).objects.filter(pk=instance.pk).update(es_critico_calculado=nuevo)
