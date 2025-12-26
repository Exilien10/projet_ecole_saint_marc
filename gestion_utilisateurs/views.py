from django.shortcuts import render


def index(request):
	"""Simple index view for `gestion_utilisateurs` app.

	Renders `gestion_utilisateurs/index.html`. Template should extend the
	project's base template and display user-management links.
	"""

	context = {
		'title': 'Gestion des utilisateurs',
	}

	return render(request, 'gestion_utilisateurs/index.html', context)
