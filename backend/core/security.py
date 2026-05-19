from django.http import JsonResponse


def axes_lockout_response(request, credentials, *args, **kwargs):
    return JsonResponse(
        {"detail": "Cuenta bloqueada temporalmente por demasiados intentos fallidos."},
        status=403,
    )
