from django.urls import path
from . import views

app_name = 'gestion_ecole'

urlpatterns = [
    # Root of the app — implement `index` view in `gestion_ecole/views.py`
    path('', views.index, name='index'),
    # Frais views
    path('frais/', views.frais_list, name='frais_list'),
    path('frais/<int:pk>/', views.frais_detail, name='frais_detail'),
    # Eleve
    path('eleves/', views.eleve_list, name='eleve_list'),
    path('eleves/<int:pk>/', views.eleve_detail, name='eleve_detail'),
    # Professeur
    path('professeurs/', views.professeur_list, name='professeur_list'),
    path('professeurs/<int:pk>/', views.professeur_detail, name='professeur_detail'),
    # Parent
    path('parents/', views.parent_list, name='parent_list'),
    path('parents/<int:pk>/', views.parent_detail, name='parent_detail'),
    # Cours
    path('cours/', views.cours_list, name='cours_list'),
    path('cours/<int:pk>/', views.cours_detail, name='cours_detail'),
    # Inscription
    path('inscriptions/', views.inscription_list, name='inscription_list'),
    path('inscriptions/<int:pk>/', views.inscription_detail, name='inscription_detail'),
    # Employe
    path('employes/', views.employe_list, name='employe_list'),
    path('employes/<int:pk>/', views.employe_detail, name='employe_detail'),
    path('employes/new/', views.employe_create, name='employe_create'),
    path('employes/<int:pk>/edit/', views.employe_update, name='employe_update'),
    path('employes/<int:pk>/delete/', views.employe_delete, name='employe_delete'),

    # Classe
    path('classes/', views.classe_list, name='classe_list'),
    path('classes/<int:pk>/', views.classe_detail, name='classe_detail'),
    path('classes/new/', views.classe_create, name='classe_create'),
    path('classes/<int:pk>/edit/', views.classe_update, name='classe_update'),
    path('classes/<int:pk>/delete/', views.classe_delete, name='classe_delete'),

    # CoursEleve
    path('cours-eleves/', views.cours_eleve_list, name='cours_eleve_list'),
    path('cours-eleves/<int:pk>/', views.cours_eleve_detail, name='cours_eleve_detail'),
    path('cours-eleves/new/', views.cours_eleve_create, name='cours_eleve_create'),
    path('cours-eleves/<int:pk>/edit/', views.cours_eleve_update, name='cours_eleve_update'),
    path('cours-eleves/<int:pk>/delete/', views.cours_eleve_delete, name='cours_eleve_delete'),

    # Evaluation
    path('evaluations/', views.evaluation_list, name='evaluation_list'),
    path('evaluations/<int:pk>/', views.evaluation_detail, name='evaluation_detail'),
    path('evaluations/new/', views.evaluation_create, name='evaluation_create'),
    path('evaluations/<int:pk>/edit/', views.evaluation_update, name='evaluation_update'),
    path('evaluations/<int:pk>/delete/', views.evaluation_delete, name='evaluation_delete'),

    # Paiement
    path('paiements/', views.paiement_list, name='paiement_list'),
    path('paiements/<int:pk>/', views.paiement_detail, name='paiement_detail'),
    path('paiements/new/', views.paiement_create, name='paiement_create'),
    path('paiements/<int:pk>/edit/', views.paiement_update, name='paiement_update'),
    path('paiements/<int:pk>/delete/', views.paiement_delete, name='paiement_delete'),

    # Regularite
    path('regularites/', views.regularite_list, name='regularite_list'),
    path('regularites/<int:pk>/', views.regularite_detail, name='regularite_detail'),
    path('regularites/new/', views.regularite_create, name='regularite_create'),
    path('regularites/<int:pk>/edit/', views.regularite_update, name='regularite_update'),
    path('regularites/<int:pk>/delete/', views.regularite_delete, name='regularite_delete'),

    # Enseignement
    path('enseignements/', views.enseignement_list, name='enseignement_list'),
    path('enseignements/<int:pk>/', views.enseignement_detail, name='enseignement_detail'),
    path('enseignements/new/', views.enseignement_create, name='enseignement_create'),
    path('enseignements/<int:pk>/edit/', views.enseignement_update, name='enseignement_update'),
    path('enseignements/<int:pk>/delete/', views.enseignement_delete, name='enseignement_delete'),

    # Horaire
    path('horaires/', views.horaire_list, name='horaire_list'),
    path('horaires/<int:pk>/', views.horaire_detail, name='horaire_detail'),
    path('horaires/new/', views.horaire_create, name='horaire_create'),
    path('horaires/<int:pk>/edit/', views.horaire_update, name='horaire_update'),
    path('horaires/<int:pk>/delete/', views.horaire_delete, name='horaire_delete'),
    # CRUD routes
    path('eleves/new/', views.eleve_create, name='eleve_create'),
    path('eleves/<int:pk>/edit/', views.eleve_update, name='eleve_update'),
    path('eleves/<int:pk>/delete/', views.eleve_delete, name='eleve_delete'),

    path('professeurs/new/', views.professeur_create, name='professeur_create'),
    path('professeurs/<int:pk>/edit/', views.professeur_update, name='professeur_update'),
    path('professeurs/<int:pk>/delete/', views.professeur_delete, name='professeur_delete'),

    path('parents/new/', views.parent_create, name='parent_create'),
    path('parents/<int:pk>/edit/', views.parent_update, name='parent_update'),
    path('parents/<int:pk>/delete/', views.parent_delete, name='parent_delete'),

    path('cours/new/', views.cours_create, name='cours_create'),
    path('cours/<int:pk>/edit/', views.cours_update, name='cours_update'),
    path('cours/<int:pk>/delete/', views.cours_delete, name='cours_delete'),

    path('inscriptions/new/', views.inscription_create, name='inscription_create'),
    path('inscriptions/<int:pk>/edit/', views.inscription_update, name='inscription_update'),
    path('inscriptions/<int:pk>/delete/', views.inscription_delete, name='inscription_delete'),
]
