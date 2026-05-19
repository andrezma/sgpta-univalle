from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/auth/", include("apps.auth_app.urls")),
    path("api/v1/process/", include("apps.process.urls")),
    path("api/v1/systems/", include("apps.system.urls")),
    path("api/v1/persons/", include("apps.person.urls")),
    path("api/v1/vendors/", include("apps.vendor.urls")),
    path("api/v1/analytics/", include("apps.analytics.urls")),
    path("api/v1/graph/", include("apps.graph.urls")),
    path("api/v1/search/", include("apps.search.urls")),
    path("api/v1/reports/", include("apps.report.urls")),
    path("api/v1/import-export/", include("apps.import_export.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
