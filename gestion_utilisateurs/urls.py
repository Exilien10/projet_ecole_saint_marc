from django.urls import path
from . import views

app_name = 'gestion_utilisateurs'

urlpatterns = [
    # Root view for user management — implement `index` in `gestion_utilisateurs/views.py`
    path('', views.index, name='index'),
]
