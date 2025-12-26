from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Count

from .models import (
	Eleve,
	Professeur,
	Employe,
	Frais,
	Parent,
	Cours,
	Inscription,
	Classe,
	CoursEleve,
	Evaluation,
	Paiement,
	Regularite,
	Enseignement,
	Horaire,
)
from .forms import (
	EleveForm,
	ProfesseurForm,
	ParentForm,
	CoursForm,
	InscriptionForm,
	EmployeForm,
	ClasseForm,
	CoursEleveForm,
	EvaluationForm,
	PaiementForm,
	RegulariteForm,
	EnseignementForm,
	HoraireForm,
)
from django.urls import reverse


def index(request):
	"""Index view grouping key models by `lieu_naiss` and rendering the
	`gestion_ecole/index.html` template.

	The template receives three querysets (lists of dicts) named:
	- `eleves_by_lieu` (fields: `lieu_naiss`, `count`)
	- `professeurs_by_lieu`
	- `employes_by_lieu`
	"""

	eleves_by_lieu = (
		Eleve.objects.values('lieu_naiss')
		.annotate(count=Count('id'))
		.order_by('-count')
	)

	professeurs_by_lieu = (
		Professeur.objects.values('lieu_naiss')
		.annotate(count=Count('id'))
		.order_by('-count')
	)

	employes_by_lieu = (
		Employe.objects.values('lieu_naiss')
		.annotate(count=Count('id'))
		.order_by('-count')
	)

	context = {
		'eleves_by_lieu': eleves_by_lieu,
		'professeurs_by_lieu': professeurs_by_lieu,
		'employes_by_lieu': employes_by_lieu,
	}

	return render(request, 'gestion_ecole/index.html', context)


def frais_list(request):
	"""Liste tous les types de frais."""
	frais_qs = Frais.objects.all().order_by('type_de_frais')
	return render(request, 'gestion_ecole/frais_list.html', {'frais_list': frais_qs})


def frais_detail(request, pk):
	"""Affiche le détail d'un frais."""
	frais = get_object_or_404(Frais, pk=pk)
	return render(request, 'gestion_ecole/frais_detail.html', {'frais': frais})


def eleve_list(request):
	"""Liste les élèves."""
	qs = Eleve.objects.select_related('parent').all().order_by('nom', 'prenom')
	return render(request, 'gestion_ecole/eleve_list.html', {'eleve_list': qs})


def eleve_detail(request, pk):
	eleve = get_object_or_404(Eleve, pk=pk)
	return render(request, 'gestion_ecole/eleve_detail.html', {'eleve': eleve})


def professeur_list(request):
	qs = Professeur.objects.all().order_by('nom', 'prenom')
	return render(request, 'gestion_ecole/professeur_list.html', {'professeur_list': qs})


def professeur_detail(request, pk):
	professeur = get_object_or_404(Professeur, pk=pk)
	return render(request, 'gestion_ecole/professeur_detail.html', {'professeur': professeur})


def parent_list(request):
	qs = Parent.objects.all().order_by('nom', 'prenom')
	return render(request, 'gestion_ecole/parent_list.html', {'parent_list': qs})


def parent_detail(request, pk):
	parent = get_object_or_404(Parent, pk=pk)
	return render(request, 'gestion_ecole/parent_detail.html', {'parent': parent})


def cours_list(request):
	qs = Cours.objects.all().order_by('nom')
	return render(request, 'gestion_ecole/cours_list.html', {'cours_list': qs})


def cours_detail(request, pk):
	cours = get_object_or_404(Cours, pk=pk)
	return render(request, 'gestion_ecole/cours_detail.html', {'cours': cours})


def inscription_list(request):
	qs = Inscription.objects.select_related('eleve', 'classe').all().order_by('-annee')
	return render(request, 'gestion_ecole/inscription_list.html', {'inscription_list': qs})


def inscription_detail(request, pk):
	inscription = get_object_or_404(Inscription, pk=pk)
	return render(request, 'gestion_ecole/inscription_detail.html', {'inscription': inscription})


# ----- CRUD views (create / update / delete) -----


def _handle_form(request, form_class, instance=None, template_title='', cancel_url=None):
	"""Helper to handle create/update forms."""
	if instance:
		form = form_class(request.POST or None, instance=instance)
	else:
		form = form_class(request.POST or None)

	if request.method == 'POST' and form.is_valid():
		obj = form.save()
		# try to redirect to detail if exists
		try:
			return redirect(obj.get_absolute_url())
		except Exception:
			return redirect(cancel_url or '/')

	return render(request, 'gestion_ecole/form.html', {
		'form': form,
		'title': template_title,
		'cancel_url': cancel_url,
	})


# Eleve CRUD
def eleve_create(request):
	return _handle_form(request, EleveForm, instance=None, template_title='Créer un élève', cancel_url=reverse('gestion_ecole:eleve_list'))


def eleve_update(request, pk):
	eleve = get_object_or_404(Eleve, pk=pk)
	return _handle_form(request, EleveForm, instance=eleve, template_title='Modifier un élève', cancel_url=reverse('gestion_ecole:eleve_detail', args=[pk]))


def eleve_delete(request, pk):
	eleve = get_object_or_404(Eleve, pk=pk)
	if request.method == 'POST':
		eleve.delete()
		return redirect('gestion_ecole:eleve_list')
	return render(request, 'gestion_ecole/confirm_delete.html', {'object': eleve, 'cancel_url': reverse('gestion_ecole:eleve_detail', args=[pk])})


# Professeur CRUD
def professeur_create(request):
	return _handle_form(request, ProfesseurForm, instance=None, template_title='Créer un professeur', cancel_url=reverse('gestion_ecole:professeur_list'))


def professeur_update(request, pk):
	professeur = get_object_or_404(Professeur, pk=pk)
	return _handle_form(request, ProfesseurForm, instance=professeur, template_title='Modifier un professeur', cancel_url=reverse('gestion_ecole:professeur_detail', args=[pk]))


def professeur_delete(request, pk):
	professeur = get_object_or_404(Professeur, pk=pk)
	if request.method == 'POST':
		professeur.delete()
		return redirect('gestion_ecole:professeur_list')
	return render(request, 'gestion_ecole/confirm_delete.html', {'object': professeur, 'cancel_url': reverse('gestion_ecole:professeur_detail', args=[pk])})


# Parent CRUD
def parent_create(request):
	return _handle_form(request, ParentForm, instance=None, template_title='Créer un parent', cancel_url=reverse('gestion_ecole:parent_list'))


def parent_update(request, pk):
	parent = get_object_or_404(Parent, pk=pk)
	return _handle_form(request, ParentForm, instance=parent, template_title='Modifier un parent', cancel_url=reverse('gestion_ecole:parent_detail', args=[pk]))


def parent_delete(request, pk):
	parent = get_object_or_404(Parent, pk=pk)
	if request.method == 'POST':
		parent.delete()
		return redirect('gestion_ecole:parent_list')
	return render(request, 'gestion_ecole/confirm_delete.html', {'object': parent, 'cancel_url': reverse('gestion_ecole:parent_detail', args=[pk])})


# Cours CRUD
def cours_create(request):
	return _handle_form(request, CoursForm, instance=None, template_title='Créer un cours', cancel_url=reverse('gestion_ecole:cours_list'))


def cours_update(request, pk):
	cours = get_object_or_404(Cours, pk=pk)
	return _handle_form(request, CoursForm, instance=cours, template_title='Modifier un cours', cancel_url=reverse('gestion_ecole:cours_detail', args=[pk]))


def cours_delete(request, pk):
	cours = get_object_or_404(Cours, pk=pk)
	if request.method == 'POST':
		cours.delete()
		return redirect('gestion_ecole:cours_list')
	return render(request, 'gestion_ecole/confirm_delete.html', {'object': cours, 'cancel_url': reverse('gestion_ecole:cours_detail', args=[pk])})


# Inscription CRUD
def inscription_create(request):
	return _handle_form(request, InscriptionForm, instance=None, template_title='Ajouter une inscription', cancel_url=reverse('gestion_ecole:inscription_list'))


def inscription_update(request, pk):
	inscription = get_object_or_404(Inscription, pk=pk)
	return _handle_form(request, InscriptionForm, instance=inscription, template_title='Modifier une inscription', cancel_url=reverse('gestion_ecole:inscription_detail', args=[pk]))


def inscription_delete(request, pk):
	inscription = get_object_or_404(Inscription, pk=pk)
	if request.method == 'POST':
		inscription.delete()
		return redirect('gestion_ecole:inscription_list')
	return render(request, 'gestion_ecole/confirm_delete.html', {'object': inscription, 'cancel_url': reverse('gestion_ecole:inscription_detail', args=[pk])})


# Employe CRUD
def employe_list(request):
	qs = Employe.objects.all().order_by('nom', 'prenom')
	return render(request, 'gestion_ecole/employe_list.html', {'employe_list': qs})


def employe_detail(request, pk):
	employe = get_object_or_404(Employe, pk=pk)
	return render(request, 'gestion_ecole/employe_detail.html', {'employe': employe})


def employe_create(request):
	return _handle_form(request, EmployeForm, instance=None, template_title="Créer un employé", cancel_url=reverse('gestion_ecole:employe_list'))


def employe_update(request, pk):
	employe = get_object_or_404(Employe, pk=pk)
	return _handle_form(request, EmployeForm, instance=employe, template_title='Modifier un employé', cancel_url=reverse('gestion_ecole:employe_detail', args=[pk]))


def employe_delete(request, pk):
	employe = get_object_or_404(Employe, pk=pk)
	if request.method == 'POST':
		employe.delete()
		return redirect('gestion_ecole:employe_list')
	return render(request, 'gestion_ecole/confirm_delete.html', {'object': employe, 'cancel_url': reverse('gestion_ecole:employe_detail', args=[pk])})


# Classe CRUD
def classe_list(request):
	qs = Classe.objects.all().order_by('nom')
	return render(request, 'gestion_ecole/classe_list.html', {'classe_list': qs})


def classe_detail(request, pk):
	classe = get_object_or_404(Classe, pk=pk)
	return render(request, 'gestion_ecole/classe_detail.html', {'classe': classe})


def classe_create(request):
	return _handle_form(request, ClasseForm, instance=None, template_title='Créer une classe', cancel_url=reverse('gestion_ecole:classe_list'))


def classe_update(request, pk):
	classe = get_object_or_404(Classe, pk=pk)
	return _handle_form(request, ClasseForm, instance=classe, template_title='Modifier une classe', cancel_url=reverse('gestion_ecole:classe_detail', args=[pk]))


def classe_delete(request, pk):
	classe = get_object_or_404(Classe, pk=pk)
	if request.method == 'POST':
		classe.delete()
		return redirect('gestion_ecole:classe_list')
	return render(request, 'gestion_ecole/confirm_delete.html', {'object': classe, 'cancel_url': reverse('gestion_ecole:classe_detail', args=[pk])})


# CoursEleve CRUD
def cours_eleve_list(request):
	qs = CoursEleve.objects.select_related('eleve', 'cours').all().order_by('pk')
	return render(request, 'gestion_ecole/cours_eleve_list.html', {'cours_eleve_list': qs})


def cours_eleve_detail(request, pk):
	ce = get_object_or_404(CoursEleve, pk=pk)
	return render(request, 'gestion_ecole/cours_eleve_detail.html', {'cours_eleve': ce})


def cours_eleve_create(request):
	return _handle_form(request, CoursEleveForm, instance=None, template_title='Assigner un cours à un élève', cancel_url=reverse('gestion_ecole:cours_eleve_list'))


def cours_eleve_update(request, pk):
	ce = get_object_or_404(CoursEleve, pk=pk)
	return _handle_form(request, CoursEleveForm, instance=ce, template_title='Modifier affectation cours-élève', cancel_url=reverse('gestion_ecole:cours_eleve_detail', args=[pk]))


def cours_eleve_delete(request, pk):
	ce = get_object_or_404(CoursEleve, pk=pk)
	if request.method == 'POST':
		ce.delete()
		return redirect('gestion_ecole:cours_eleve_list')
	return render(request, 'gestion_ecole/confirm_delete.html', {'object': ce, 'cancel_url': reverse('gestion_ecole:cours_eleve_detail', args=[pk])})


# Evaluation CRUD
def evaluation_list(request):
	qs = Evaluation.objects.select_related('eleve', 'cours').all().order_by('-date')
	return render(request, 'gestion_ecole/evaluation_list.html', {'evaluation_list': qs})


def evaluation_detail(request, pk):
	evaluation = get_object_or_404(Evaluation, pk=pk)
	return render(request, 'gestion_ecole/evaluation_detail.html', {'evaluation': evaluation})


def evaluation_create(request):
	return _handle_form(request, EvaluationForm, instance=None, template_title='Ajouter une évaluation', cancel_url=reverse('gestion_ecole:evaluation_list'))


def evaluation_update(request, pk):
	evaluation = get_object_or_404(Evaluation, pk=pk)
	return _handle_form(request, EvaluationForm, instance=evaluation, template_title='Modifier une évaluation', cancel_url=reverse('gestion_ecole:evaluation_detail', args=[pk]))


def evaluation_delete(request, pk):
	evaluation = get_object_or_404(Evaluation, pk=pk)
	if request.method == 'POST':
		evaluation.delete()
		return redirect('gestion_ecole:evaluation_list')
	return render(request, 'gestion_ecole/confirm_delete.html', {'object': evaluation, 'cancel_url': reverse('gestion_ecole:evaluation_detail', args=[pk])})


# Paiement CRUD
def paiement_list(request):
	qs = Paiement.objects.select_related('eleve').all().order_by('-date')
	return render(request, 'gestion_ecole/paiement_list.html', {'paiement_list': qs})


def paiement_detail(request, pk):
	paiement = get_object_or_404(Paiement, pk=pk)
	return render(request, 'gestion_ecole/paiement_detail.html', {'paiement': paiement})


def paiement_create(request):
	return _handle_form(request, PaiementForm, instance=None, template_title='Enregistrer un paiement', cancel_url=reverse('gestion_ecole:paiement_list'))


def paiement_update(request, pk):
	paiement = get_object_or_404(Paiement, pk=pk)
	return _handle_form(request, PaiementForm, instance=paiement, template_title='Modifier un paiement', cancel_url=reverse('gestion_ecole:paiement_detail', args=[pk]))


def paiement_delete(request, pk):
	paiement = get_object_or_404(Paiement, pk=pk)
	if request.method == 'POST':
		paiement.delete()
		return redirect('gestion_ecole:paiement_list')
	return render(request, 'gestion_ecole/confirm_delete.html', {'object': paiement, 'cancel_url': reverse('gestion_ecole:paiement_detail', args=[pk])})


# Regularite CRUD
def regularite_list(request):
	qs = Regularite.objects.select_related('eleve').all().order_by('-date')
	return render(request, 'gestion_ecole/regularite_list.html', {'regularite_list': qs})


def regularite_detail(request, pk):
	regularite = get_object_or_404(Regularite, pk=pk)
	return render(request, 'gestion_ecole/regularite_detail.html', {'regularite': regularite})


def regularite_create(request):
	return _handle_form(request, RegulariteForm, instance=None, template_title='Ajouter une régularité', cancel_url=reverse('gestion_ecole:regularite_list'))


def regularite_update(request, pk):
	regularite = get_object_or_404(Regularite, pk=pk)
	return _handle_form(request, RegulariteForm, instance=regularite, template_title='Modifier une régularité', cancel_url=reverse('gestion_ecole:regularite_detail', args=[pk]))


def regularite_delete(request, pk):
	regularite = get_object_or_404(Regularite, pk=pk)
	if request.method == 'POST':
		regularite.delete()
		return redirect('gestion_ecole:regularite_list')
	return render(request, 'gestion_ecole/confirm_delete.html', {'object': regularite, 'cancel_url': reverse('gestion_ecole:regularite_detail', args=[pk])})


# Enseignement CRUD
def enseignement_list(request):
	qs = Enseignement.objects.select_related('professeur', 'cours').all().order_by('pk')
	return render(request, 'gestion_ecole/enseignement_list.html', {'enseignement_list': qs})


def enseignement_detail(request, pk):
	ens = get_object_or_404(Enseignement, pk=pk)
	return render(request, 'gestion_ecole/enseignement_detail.html', {'enseignement': ens})


def enseignement_create(request):
	return _handle_form(request, EnseignementForm, instance=None, template_title='Ajouter un enseignement', cancel_url=reverse('gestion_ecole:enseignement_list'))


def enseignement_update(request, pk):
	ens = get_object_or_404(Enseignement, pk=pk)
	return _handle_form(request, EnseignementForm, instance=ens, template_title='Modifier un enseignement', cancel_url=reverse('gestion_ecole:enseignement_detail', args=[pk]))


def enseignement_delete(request, pk):
	ens = get_object_or_404(Enseignement, pk=pk)
	if request.method == 'POST':
		ens.delete()
		return redirect('gestion_ecole:enseignement_list')
	return render(request, 'gestion_ecole/confirm_delete.html', {'object': ens, 'cancel_url': reverse('gestion_ecole:enseignement_detail', args=[pk])})


# Horaire CRUD
def horaire_list(request):
	qs = Horaire.objects.select_related('classe', 'cours').all().order_by('jour')
	return render(request, 'gestion_ecole/horaire_list.html', {'horaire_list': qs})


def horaire_detail(request, pk):
	horaire = get_object_or_404(Horaire, pk=pk)
	return render(request, 'gestion_ecole/horaire_detail.html', {'horaire': horaire})


def horaire_create(request):
	return _handle_form(request, HoraireForm, instance=None, template_title='Ajouter un horaire', cancel_url=reverse('gestion_ecole:horaire_list'))


def horaire_update(request, pk):
	horaire = get_object_or_404(Horaire, pk=pk)
	return _handle_form(request, HoraireForm, instance=horaire, template_title='Modifier un horaire', cancel_url=reverse('gestion_ecole:horaire_detail', args=[pk]))


def horaire_delete(request, pk):
	horaire = get_object_or_404(Horaire, pk=pk)
	if request.method == 'POST':
		horaire.delete()
		return redirect('gestion_ecole:horaire_list')
	return render(request, 'gestion_ecole/confirm_delete.html', {'object': horaire, 'cancel_url': reverse('gestion_ecole:horaire_detail', args=[pk])})

