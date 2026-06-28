# main/views.py
from django.views.generic import ListView
from .models import Maqola

class MaqolaList(ListView):
    model = Maqola
    template_name = 'main/maqola.html'
    context_object_name = 'maqolalar'
    paginate_by = 1 # <--- Har bitta sahifada 2 tadan maqola ko'rsatadi