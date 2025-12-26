from django import forms
from django.forms import ModelForm
from django.core.exceptions import ValidationError

# Import des modèles utilisés par les formulaires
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


# Exemples de ModelForm — adaptez les `fields` selon vos besoins


class BootstrapFormMixin:
    """Mixin qui applique des classes CSS Bootstrap aux widgets des champs.

    - `Select` -> `form-select`
    - `CheckboxInput` -> `form-check-input`
    - autres widgets -> `form-control`
    Les champs `DateInput` reçoivent `type="date"` si possible.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            widget = field.widget
            existing = widget.attrs.get('class', '')
            # Choose bootstrap class based on widget type
            if isinstance(widget, forms.CheckboxInput):
                bclass = 'form-check-input'
            elif isinstance(widget, forms.Select) or isinstance(widget, forms.SelectMultiple):
                bclass = 'form-select'
            else:
                bclass = 'form-control'
            widget.attrs['class'] = (existing + ' ' + bclass).strip()
            # Use HTML5 date input when appropriate
            if isinstance(widget, (forms.DateInput,)):
                widget.attrs.setdefault('type', 'date')


class ProfesseurForm(BootstrapFormMixin, ModelForm):
    class Meta:
        model = Professeur
        fields = '__all__'


class ParentForm(BootstrapFormMixin, ModelForm):
    class Meta:
        model = Parent
        fields = '__all__'


class EleveForm(BootstrapFormMixin, ModelForm):
    class Meta:
        model = Eleve
        fields = ['nom', 'prenom', 'sexe', 'date_naiss', 'lieu_naiss', 'email', 'adresse', 'parent']


class EmployeForm(BootstrapFormMixin, ModelForm):
    class Meta:
        model = Employe
        fields = '__all__'


class ClasseForm(BootstrapFormMixin, ModelForm):
    class Meta:
        model = Classe
        fields = '__all__'


class CoursForm(BootstrapFormMixin, ModelForm):
    class Meta:
        model = Cours
        fields = '__all__'

    def clean_coefficient(self):
        coef = self.cleaned_data.get('coefficient')
        if coef is not None and coef <= 0:
            raise ValidationError('Le coefficient doit être strictement positif.')
        return coef


class FraisForm(BootstrapFormMixin, ModelForm):
    class Meta:
        model = Frais
        fields = '__all__'

    def clean_montant(self):
        montant = self.cleaned_data.get('montant')
        if montant is not None and montant < 0:
            raise ValidationError('Le montant doit être positif ou nul.')
        return montant


class CoursEleveForm(BootstrapFormMixin, ModelForm):
    class Meta:
        model = CoursEleve
        fields = '__all__'


class EvaluationForm(BootstrapFormMixin, ModelForm):
    class Meta:
        model = Evaluation
        fields = '__all__'


class PaiementForm(BootstrapFormMixin, ModelForm):
    class Meta:
        model = Paiement
        fields = '__all__'

    def clean_montant(self):
        montant = self.cleaned_data.get('montant')
        if montant is not None and montant <= 0:
            raise ValidationError('Le montant du paiement doit être strictement positif.')
        return montant


class RegulariteForm(BootstrapFormMixin, ModelForm):
    class Meta:
        model = Regularite
        fields = '__all__'


class EnseignementForm(BootstrapFormMixin, ModelForm):
    class Meta:
        model = Enseignement
        fields = '__all__'


class HoraireForm(BootstrapFormMixin, ModelForm):
    class Meta:
        model = Horaire
        fields = '__all__'


class InscriptionForm(BootstrapFormMixin, ModelForm):
    class Meta:
        model = Inscription
        fields = '__all__'




