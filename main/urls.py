from django.urls import path
from .views import MaqolaList

urlpatterns = [
    path('', MaqolaList.as_view(), name='home'),             # http://127.0.0.1:8000/ ochilganda
    path('dashboard/', MaqolaList.as_view(), name='dashboard'), # http://127.0.0.1:8000/dashboard/ ochilganda
]