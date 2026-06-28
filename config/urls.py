from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # 1. Unfold admin paneli (Har doim eng tepada turishi shart)
    path('admin/', admin.site.urls),
    
    # 2. Sizning asosiy saytingiz (main ilovasi) uchun URL manzillar
    path('', include('main.urls')), 
]

# 3. Rasm va media fayllar yuklansa, ular brauzerda to'g'ri ochilishi uchun sozlama
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)