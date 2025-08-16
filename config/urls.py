from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("catalogs/", include("catalogs.urls", namespace="catalogs")),
    path("users/", include("users.urls", namespace="users")),
]
