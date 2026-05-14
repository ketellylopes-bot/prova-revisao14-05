from django.urls import path

from .views import lista,detalhe

app_name = 'filmes'

urlpatterns = [
    path('lista/', lista, name='lista'),
    path('detalhe/', detalhe, name='detalhe'),
]