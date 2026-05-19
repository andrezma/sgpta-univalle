import factory
from factory.django import DjangoModelFactory
from django.utils import timezone


class UsuarioFactory(DjangoModelFactory):
    class Meta:
        model = "auth_app.Usuario"

    username = factory.Sequence(lambda n: f"user{n}")
    email = factory.Sequence(lambda n: f"user{n}@correounivalle.edu.co")
    rol = "ANALISTA"
    is_active = True

    @classmethod
    def _create(cls, model_class, *args, **kwargs):
        manager = cls._get_manager(model_class)
        return manager.create_user(*args, **kwargs)


class EjeFactory(DjangoModelFactory):
    class Meta:
        model = "process.Eje"

    codigo = factory.Sequence(lambda n: f"E{n}")
    nombre = factory.Sequence(lambda n: f"Eje {n}")
    tipo = "ESTRATEGICO"
    descripcion = ""


class ProcesoFactory(DjangoModelFactory):
    class Meta:
        model = "process.Proceso"

    codigo = factory.Sequence(lambda n: f"P-{n:02d}")
    nombre = factory.Sequence(lambda n: f"Proceso {n}")
    descripcion = ""
    eje = factory.SubFactory(EjeFactory)


class SubprocesoFactory(DjangoModelFactory):
    class Meta:
        model = "process.Subproceso"

    codigo = factory.Sequence(lambda n: f"SP-{n:02d}")
    nombre = factory.Sequence(lambda n: f"Subproceso {n}")
    descripcion = ""
    proceso = factory.SubFactory(ProcesoFactory)


class ProcedimientoFactory(DjangoModelFactory):
    class Meta:
        model = "process.Procedimiento"

    descripcion = factory.Sequence(lambda n: f"Ejecutar paso {n}")
    orden = factory.Sequence(lambda n: n + 1)
    subproceso = factory.SubFactory(SubprocesoFactory)


class ProveedorFactory(DjangoModelFactory):
    class Meta:
        model = "vendor.Proveedor"

    nombre = factory.Sequence(lambda n: f"Proveedor {n}")
    nit = factory.Sequence(lambda n: f"900{n:06d}-1")
    email = factory.Sequence(lambda n: f"proveedor{n}@example.com")


class SistemaFactory(DjangoModelFactory):
    class Meta:
        model = "system.Sistema"

    nombre = factory.Sequence(lambda n: f"Sistema {n}")
    tipo = "INTERNO"
    estado = "ACTIVO"
    criticidad = "MEDIA"
    descripcion = ""


class PersonaFactory(DjangoModelFactory):
    class Meta:
        model = "person.Persona"

    nombres = factory.Sequence(lambda n: f"Nombre{n}")
    apellidos = factory.Sequence(lambda n: f"Apellido{n}")
    email = factory.Sequence(lambda n: f"persona{n}@correounivalle.edu.co")
    cargo = "Profesional"
    dependencia = "DITIC"
    estado = True


class ContratoFactory(DjangoModelFactory):
    class Meta:
        model = "vendor.Contrato"

    proveedor = factory.SubFactory(ProveedorFactory)
    tipo = "LICENCIA"
    vigencia_desde = factory.LazyFunction(lambda: timezone.now().date())
    vigencia_hasta = factory.LazyFunction(
        lambda: timezone.now().date().replace(year=timezone.now().year + 1)
    )
    monto = "10000000.00"
    estado = "ACTIVO"
