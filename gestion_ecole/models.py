from django.db import models
from django.urls import reverse


# Professeur model
# Représente un enseignant/chargé d'enseignement de l'établissement.
#   `gestion_ecole:professeur_detail` (à ajouter dans `gestion_ecole/urls.py`).
class Professeur(models.Model):
	"""Représente un professeur.

	Champs:
	- `nom`, `prenom`: nom et prénom du professeur
	- `sexe`: 'M' ou 'F'
	- `tel`: numéro de téléphone
	- `email`: adresse email
	- `niveau`: niveau d'enseignement / grade
	- `cin`: carte d'identité nationale (unique)
	- `date_naiss`: date de naissance
	- `lieu_naiss`: lieu de naissance
	"""

	SEXE_CHOICES = (
		("M", "Masculin"),
		("F", "Féminin"),
	)

	nom = models.CharField(max_length=100)
	prenom = models.CharField(max_length=100)
	sexe = models.CharField(max_length=1, choices=SEXE_CHOICES)
	tel = models.CharField(max_length=20, blank=True)
	email = models.EmailField(blank=True)
	niveau = models.CharField(max_length=50, blank=True)
	cin = models.CharField(max_length=30, unique=True)
	date_naiss = models.DateField(null=True, blank=True)
	lieu_naiss = models.CharField(max_length=100, blank=True)

	class Meta:
		ordering = ["nom", "prenom"]
		verbose_name = "Professeur"
		verbose_name_plural = "Professeurs"

	def __str__(self) -> str:
		return f"{self.nom} {self.prenom}"

	def get_absolute_url(self):
		"""Retourne l'URL canonique pour la page detail du professeur.

		Implémente `reverse('gestion_ecole:professeur_detail', args=[pk])`.
		Assurez-vous d'ajouter la route `professeur_detail` dans `gestion_ecole/urls.py` si nécessaire.
		"""
		return reverse("gestion_ecole:professeur_detail", args=[str(self.pk)])


# Parent model (similar style to Professeur)
class Parent(models.Model):
	"""Représente un parent d'élève.

	Champs:
	- `nom`, `prenom`: nom et prénom du parent
	- `adresse`: adresse postale
	- `tel`: numéro de téléphone
	- `email`: adresse email
	- `cin`: carte d'identité nationale (unique)
	- `sexe`: 'M' ou 'F'

	Instructions:
	- Après modifications, exécuter `python manage.py makemigrations` puis `python manage.py migrate`.
	- `get_absolute_url()` renvoie `gestion_ecole:parent_detail` (ajouter la route si nécessaire).
	"""

	SEXE_CHOICES = (
		("M", "Masculin"),
		("F", "Féminin"),
	)

	nom = models.CharField(max_length=100)
	prenom = models.CharField(max_length=100)
	adresse = models.CharField(max_length=255, blank=True)
	tel = models.CharField(max_length=20, blank=True)
	email = models.EmailField(blank=True)
	cin = models.CharField(max_length=30, unique=True)
	sexe = models.CharField(max_length=1, choices=SEXE_CHOICES)

	class Meta:
		ordering = ["nom", "prenom"]
		verbose_name = "Parent"
		verbose_name_plural = "Parents"

	def __str__(self) -> str:
		return f"{self.nom} {self.prenom}"

	def get_absolute_url(self):
		"""Retourne l'URL canonique pour la page détail du parent.

		Utilise `reverse('gestion_ecole:parent_detail', args=[pk])`.
		"""
		return reverse("gestion_ecole:parent_detail", args=[str(self.pk)])


# Eleve model (élève)
class Eleve(models.Model):
	"""Représente un élève inscrit dans l'établissement.

	Champs:
	- `nom`, `prenom`: nom et prénom de l'élève
	- `sexe`: 'M' ou 'F'
	- `date_naiss`: date de naissance
	- `lieu_naiss`: lieu de naissance
	- `email`: adresse email
	- `adresse`: adresse postale
	- `parent`: référence vers `Parent` (clé étrangère)

	Après modifications: `python manage.py makemigrations` puis `python manage.py migrate`.
	"""

	SEXE_CHOICES = (
		("M", "Masculin"),
		("F", "Féminin"),
	)

	nom = models.CharField(max_length=100)
	prenom = models.CharField(max_length=100)
	sexe = models.CharField(max_length=1, choices=SEXE_CHOICES)
	date_naiss = models.DateField(null=True, blank=True)
	lieu_naiss = models.CharField(max_length=100, blank=True)
	email = models.EmailField(blank=True)
	adresse = models.CharField(max_length=255, blank=True)
	parent = models.ForeignKey('Parent', on_delete=models.SET_NULL, null=True, blank=True, related_name='eleves')

	class Meta:
		ordering = ["nom", "prenom"]
		verbose_name = "Élève"
		verbose_name_plural = "Élèves"

	def __str__(self) -> str:
		return f"{self.nom} {self.prenom}"

	def get_absolute_url(self):
		"""Retourne l'URL canonique pour la page détail de l'élève.

		Utilise `reverse('gestion_ecole:eleve_detail', args=[pk])`.
		"""
		return reverse("gestion_ecole:eleve_detail", args=[str(self.pk)])


# Employe model (personnel / employés)
class Employe(models.Model):
	"""Représente un employé du personnel.

	Champs:
	- `nom`, `prenom`: nom et prénom
	- `sexe`: 'M' ou 'F'
	- `date_naiss`: date de naissance
	- `lieu_naiss`: lieu de naissance
	- `email`: adresse email
	- `tel`: numéro de téléphone
	- `cin`: carte d'identité nationale (unique)
	- `fonction`: fonction/poste occupé

	Après modifications: `python manage.py makemigrations` puis `python manage.py migrate`.
	"""

	SEXE_CHOICES = (
		("M", "Masculin"),
		("F", "Féminin"),
	)

	nom = models.CharField(max_length=100)
	prenom = models.CharField(max_length=100)
	sexe = models.CharField(max_length=1, choices=SEXE_CHOICES)
	date_naiss = models.DateField(null=True, blank=True)
	lieu_naiss = models.CharField(max_length=100, blank=True)
	email = models.EmailField(blank=True)
	tel = models.CharField(max_length=20, blank=True)
	cin = models.CharField(max_length=30, unique=True)
	fonction = models.CharField(max_length=100, blank=True)

	class Meta:
		ordering = ["nom", "prenom"]
		verbose_name = "Employé"
		verbose_name_plural = "Employés"

	def __str__(self) -> str:
		return f"{self.nom} {self.prenom} ({self.fonction})" if self.fonction else f"{self.nom} {self.prenom}"

	def get_absolute_url(self):
		"""Retourne l'URL canonique pour la page détail de l'employé.

		Utilise `reverse('gestion_ecole:employe_detail', args=[pk])`.
		"""
		return reverse("gestion_ecole:employe_detail", args=[str(self.pk)])


# Classe model (classe scolaire)
class Classe(models.Model):
	"""Représente une classe/salle de niveau (ex: '6A', 'Terminale A').

	Champs:
	- `nom`: nom ou code de la classe (doit être unique)

	Après modifications: exécuter `python manage.py makemigrations` puis `python manage.py migrate`.
	"""

	nom = models.CharField(max_length=100, unique=True)

	class Meta:
		ordering = ["nom"]
		verbose_name = "Classe"
		verbose_name_plural = "Classes"

	def __str__(self) -> str:
		return self.nom

	def get_absolute_url(self):
		"""Retourne l'URL canonique pour la page détail de la classe.

		Utilise `reverse('gestion_ecole:classe_detail', args=[pk])`.
		"""
		return reverse("gestion_ecole:classe_detail", args=[str(self.pk)])


# Cours model
class Cours(models.Model):
	"""Représente un cours ou matière.

	Champs:
	- `nom`: nom du cours (ex: Mathématiques)
	- `coefficient`: coefficient du cours (poids dans la moyenne)

	Après modifications: `python manage.py makemigrations` puis `python manage.py migrate`.
	"""

	nom = models.CharField(max_length=200)
	coefficient = models.DecimalField(max_digits=5, decimal_places=2, default=1.00)

	class Meta:
		ordering = ["nom"]
		verbose_name = "Cours"
		verbose_name_plural = "Cours"

	def __str__(self) -> str:
		return f"{self.nom} (coef: {self.coefficient})"

	def get_absolute_url(self):
		"""Retourne l'URL canonique pour la page détail du cours.

		Utilise `reverse('gestion_ecole:cours_detail', args=[pk])`.
		"""
		return reverse('gestion_ecole:cours_detail', args=[str(self.pk)])


# Inscription model (affectation d'un élève à une classe pour une année)
class Inscription(models.Model):
	"""Représente l'inscription d'un élève dans une classe pour une année donnée.

	Champs:
	- `eleve`: FK vers `Eleve`
	- `classe`: FK vers `Classe`
	- `annee`: année scolaire (ex: '2024-2025')

	Contraintes:
	- `(eleve, classe, annee)` est unique pour éviter les doublons d'inscription.

	Après modifications: `python manage.py makemigrations` puis `python manage.py migrate`.
	"""

	eleve = models.ForeignKey('Eleve', on_delete=models.CASCADE, related_name='inscriptions')
	classe = models.ForeignKey('Classe', on_delete=models.CASCADE, related_name='inscriptions')
	annee = models.CharField(max_length=20)

	class Meta:
		unique_together = (('eleve', 'classe', 'annee'),)
		ordering = ['-annee', 'classe', 'eleve']
		verbose_name = 'Inscription'
		verbose_name_plural = 'Inscriptions'

	def __str__(self) -> str:
		return f"{self.eleve} → {self.classe} ({self.annee})"

	def get_absolute_url(self):
		"""Retourne l'URL canonique pour la page détail de l'inscription.

		Utilise `reverse('gestion_ecole:inscription_detail', args=[pk])`.
		"""
		return reverse('gestion_ecole:inscription_detail', args=[str(self.pk)])


# Frais model (types de frais / montants)
class Frais(models.Model):
	"""Représente un type de frais ou une entrée de frais.

	Champs:
	- `montant`: montant du frais (utiliser `DecimalField` pour précision monétaire)
	- `type_de_frais`: description / type (ex: "scolarité", "inscription")

	Notes:
	- Précision de `montant` définie par `max_digits` et `decimal_places`.
	- `get_absolute_url()` renvoie `gestion_ecole:frais_detail`.
	"""

	montant = models.DecimalField(max_digits=10, decimal_places=2)
	type_de_frais = models.CharField(max_length=100)

	class Meta:
		ordering = ["type_de_frais"]
		verbose_name = "Frais"
		verbose_name_plural = "Frais"

	def __str__(self) -> str:
		return f"{self.type_de_frais} — {self.montant}"

	def get_absolute_url(self):
		"""Retourne l'URL canonique pour la page détail du frais.

		Utilise `reverse('gestion_ecole:frais_detail', args=[pk])`.
		"""
		return reverse("gestion_ecole:frais_detail", args=[str(self.pk)])


# CoursEleve model — table de relation entre `Eleve` et `Cours`
class CoursEleve(models.Model):
	"""Représente l'inscription d'un élève à un cours pour une année donnée.

	Champs:
	- `eleve`: FK vers `Eleve`
	- `cours`: FK vers `Cours` (le modèle `Cours` doit être défini séparément)
	- `annee`: année scolaire (ex: '2024-2025')

	Contraintes:
	- `(eleve, cours, annee)` est unique pour éviter les doublons.

	Notes:
	- Si le modèle `Cours` n'existe pas encore, créez-le dans `gestion_ecole/models.py`.
	- Après modifications: `python manage.py makemigrations && python manage.py migrate`.
	"""

	eleve = models.ForeignKey('Eleve', on_delete=models.CASCADE, related_name='cours_inscriptions')
	cours = models.ForeignKey('Cours', on_delete=models.CASCADE, related_name='eleves_inscrits')
	annee = models.CharField(max_length=20)

	class Meta:
		unique_together = (('eleve', 'cours', 'annee'),)
		ordering = ['annee', 'eleve']
		verbose_name = 'InscriptionCours'
		verbose_name_plural = 'InscriptionsCours'

	def __str__(self) -> str:
		return f"{self.eleve} — {self.cours} ({self.annee})"

	def get_absolute_url(self):
		"""Retourne l'URL canonique pour la page détail de l'inscription.

		Utilise `reverse('gestion_ecole:cours_eleve_detail', args=[pk])`.
		"""
		return reverse('gestion_ecole:cours_eleve_detail', args=[str(self.pk)])


# Evaluation model (notes / évaluations)
class Evaluation(models.Model):
	"""Représente une évaluation (note) d'un élève pour un cours à une date/une période donnée.

	Champs:
	- `eleve`: FK vers `Eleve`
	- `cours`: FK vers `Cours` (définir le modèle `Cours` si absent)
	- `date`: date de l'évaluation
	- `notes`: valeur de la note (utiliser `DecimalField` pour précision)
	- `periode`: période/semestre/session (ex: 'Trimestre 1', 'Semestre 2')

	Contraintes:
	- On peut imposer l'unicité sur `(eleve, cours, date, periode)` pour éviter les doublons.

	Après modifications: `python manage.py makemigrations` puis `python manage.py migrate`.
	"""

	eleve = models.ForeignKey('Eleve', on_delete=models.CASCADE, related_name='evaluations')
	cours = models.ForeignKey('Cours', on_delete=models.CASCADE, related_name='evaluations')
	date = models.DateField()
	notes = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
	periode = models.CharField(max_length=100, blank=True)

	class Meta:
		unique_together = (('eleve', 'cours', 'date', 'periode'),)
		ordering = ['-date', 'eleve']
		verbose_name = 'Évaluation'
		verbose_name_plural = 'Évaluations'

	def __str__(self) -> str:
		return f"{self.eleve} — {self.cours} ({self.date}) : {self.notes}"

	def get_absolute_url(self):
		"""Retourne l'URL canonique pour la page détail de l'évaluation.

		Utilise `reverse('gestion_ecole:evaluation_detail', args=[pk])`.
		"""
		return reverse('gestion_ecole:evaluation_detail', args=[str(self.pk)])


# Paiement model (paiements / transactions)
class Paiement(models.Model):
	"""Représente un paiement effectué pour un élève associé à un type de frais.

	Champs:
	- `montant`: montant payé (DecimalField)
	- `date`: date du paiement
	- `balance`: solde restant après paiement (DecimalField)
	- `eleve`: FK vers `Eleve`
	- `frais`: FK vers `Frais`

	Notes:
	- Utiliser `DecimalField` pour précision monétaire.
	- Après modifications: `python manage.py makemigrations` puis `python manage.py migrate`.
	"""

	montant = models.DecimalField(max_digits=10, decimal_places=2)
	date = models.DateField()
	balance = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
	eleve = models.ForeignKey('Eleve', on_delete=models.CASCADE, related_name='paiements')
	frais = models.ForeignKey('Frais', on_delete=models.SET_NULL, null=True, blank=True, related_name='paiements')

	class Meta:
		ordering = ['-date']
		verbose_name = 'Paiement'
		verbose_name_plural = 'Paiements'

	def __str__(self) -> str:
		return f"{self.eleve} — {self.montant} le {self.date}"

	def get_absolute_url(self):
		"""Retourne l'URL canonique pour la page détail du paiement.

		Utilise `reverse('gestion_ecole:paiement_detail', args=[pk])`.
		"""
		return reverse('gestion_ecole:paiement_detail', args=[str(self.pk)])


# Regularite model (assiduité / ponctualité)
class Regularite(models.Model):
	"""Représente les informations de présence pour un élève à une date donnée.

	Champs:
	- `eleve`: FK vers `Eleve`
	- `absence`: nombre d'absences pour la journée (int, défaut 0)
	- `retard`: nombre de retards pour la journée (int, défaut 0)
	- `date`: date de l'enregistrement

	Contraintes:
	- On peut imposer l'unicité sur `(eleve, date)` pour éviter les doublons.

	Après modifications: `python manage.py makemigrations` puis `python manage.py migrate`.
	"""

	eleve = models.ForeignKey('Eleve', on_delete=models.CASCADE, related_name='regularites')
	absence = models.IntegerField(default=0)
	retard = models.IntegerField(default=0)
	date = models.DateField()

	class Meta:
		unique_together = (('eleve', 'date'),)
		ordering = ['-date', 'eleve']
		verbose_name = 'Régularité'
		verbose_name_plural = 'Régularités'

	def __str__(self) -> str:
		return f"{self.eleve} — {self.date} (abs:{self.absence}, ret:{self.retard})"

	def get_absolute_url(self):
		"""Retourne l'URL canonique pour la page détail de la régularité.

		Utilise `reverse('gestion_ecole:regularite_detail', args=[pk])`.
		"""
		return reverse('gestion_ecole:regularite_detail', args=[str(self.pk)])


# Horaire model (emploi du temps / affectation horaire)
class Horaire(models.Model):
	"""Représente l'horaire d'un cours pour une classe donné(e) et le professeur responsable.

	Champs:
	- `classe`: FK vers `Classe`
	- `cours`: FK vers `Cours` (créer un modèle `Cours` si absent)
	- `professeur`: FK vers `Professeur` (peut être nul si non affecté)
	- `heures`: nombre d'heures (entier positif, ex: heures par semaine)

	Contraintes:
	- On peut vouloir imposer l'unicité `(classe, cours, professeur)` pour éviter les doublons.

	Après modifications: `python manage.py makemigrations` puis `python manage.py migrate`.
	"""

	classe = models.ForeignKey('Classe', on_delete=models.CASCADE, related_name='horaires')
	cours = models.ForeignKey('Cours', on_delete=models.CASCADE, related_name='horaires')
	professeur = models.ForeignKey('Professeur', on_delete=models.SET_NULL, null=True, blank=True, related_name='horaires')
	heures = models.PositiveIntegerField(default=0)

	class Meta:
		unique_together = (('classe', 'cours', 'professeur'),)
		ordering = ['classe', 'cours']
		verbose_name = 'Horaire'
		verbose_name_plural = 'Horaires'

	def __str__(self) -> str:
		prof = f" — {self.professeur}" if self.professeur else ""
		return f"{self.classe} · {self.cours} ({self.heures}h){prof}"

	def get_absolute_url(self):
		"""Retourne l'URL canonique pour la page détail de l'horaire.

		Utilise `reverse('gestion_ecole:horaire_detail', args=[pk])`.
		"""
		return reverse('gestion_ecole:horaire_detail', args=[str(self.pk)])


# Enseignement model (relation Professeur <-> Cours)
class Enseignement(models.Model):
	"""Relie un `Professeur` à un `Cours` qu'il/elle dispense.

	Champs:
	- `professeur`: FK vers `Professeur`
	- `cours`: FK vers `Cours` (définir `Cours` si absent)

	Contraintes:
	- `(professeur, cours)` doit être unique pour éviter les doublons d'affectation.

	Notes:
	- Si le modèle `Cours` n'existe pas, créez un modèle minimal `Cours` (par ex. `code`, `titre`).
	- Après modification: `python manage.py makemigrations` puis `python manage.py migrate`.
	"""

	professeur = models.ForeignKey('Professeur', on_delete=models.CASCADE, related_name='enseignements')
	cours = models.ForeignKey('Cours', on_delete=models.CASCADE, related_name='enseignements')

	class Meta:
		unique_together = (('professeur', 'cours'),)
		ordering = ['professeur']
		verbose_name = 'Enseignement'
		verbose_name_plural = 'Enseignements'

	def __str__(self) -> str:
		return f"{self.professeur} → {self.cours}"

	def get_absolute_url(self):
		"""Retourne l'URL canonique pour la page détail de l'affectation d'enseignement.

		Utilise `reverse('gestion_ecole:enseignement_detail', args=[pk])`.
		"""
		return reverse('gestion_ecole:enseignement_detail', args=[str(self.pk)])





