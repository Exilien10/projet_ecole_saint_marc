from django.contrib import admin

# Import des modèles et enregistrement simple dans l'interface d'administration
from .models import (
	Professeur,
	Parent,
	Eleve,
	Employe,
	Classe,
	Cours,
	Frais,
	CoursEleve,
	Evaluation,
	Paiement,
	Regularite,
	Enseignement,
	Horaire,
	Inscription,
)


admin.site.register([
	Professeur,
	Parent,
	Eleve,
	Employe,
	Classe,
	Cours,
	Frais,
	CoursEleve,
	Evaluation,
	Paiement,
	Regularite,
	Enseignement,
	Horaire,
	Inscription,
])
