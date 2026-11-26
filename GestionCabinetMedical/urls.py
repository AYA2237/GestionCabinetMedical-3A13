from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

# Titres du Dashboard Admin
admin.site.site_header = 'Cabinet Médical - Administration'
admin.site.site_title = 'Cabinet Médical'
admin.site.index_title = 'Gestion des rendez-vous'

urlpatterns = [
    path('admin/', admin.site.urls),
]

# Permet d'ouvrir les ordonnances (fichiers MEDIA) en développement
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)