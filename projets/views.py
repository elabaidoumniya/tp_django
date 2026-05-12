from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Projet, Tache


# ── Projets ──────────────────────────────────────────────────────────────────

def liste_projets(request):
    projets = Projet.objects.all()
    return render(request, 'projets/liste.html', {'projets': projets})


def detail_projet(request, id):
    projet = get_object_or_404(Projet, id=id)
    taches = projet.taches.all()
    return render(request, 'projets/detail.html', {'projet': projet, 'taches': taches})


def creer_projet(request):
    if request.method == 'POST':
        Projet.objects.create(
            nom         = request.POST['nom'],
            description = request.POST.get('description', ''),
            statut      = request.POST.get('statut', 'actif'),
            date_debut  = request.POST.get('date_debut') or None,
            date_fin    = request.POST.get('date_fin')   or None,
        )
        messages.success(request, 'Projet créé avec succès !')
        return redirect('liste_projets')
    return render(request, 'projets/form_projet.html')


def modifier_projet(request, id):
    projet = get_object_or_404(Projet, id=id)
    if request.method == 'POST':
        projet.nom         = request.POST['nom']
        projet.description = request.POST.get('description', '')
        projet.statut      = request.POST.get('statut', 'actif')
        projet.date_debut  = request.POST.get('date_debut') or None
        projet.date_fin    = request.POST.get('date_fin')   or None
        projet.save()
        messages.success(request, 'Projet modifié avec succès !')
        return redirect('detail_projet', id=projet.id)
    return render(request, 'projets/form_projet.html', {'projet': projet})


def supprimer_projet(request, id):
    projet = get_object_or_404(Projet, id=id)
    projet.delete()
    messages.success(request, 'Projet supprimé.')
    return redirect('liste_projets')


# ── Tâches ───────────────────────────────────────────────────────────────────

def creer_tache(request, projet_id):
    projet = get_object_or_404(Projet, id=projet_id)
    if request.method == 'POST':
        Tache.objects.create(
            projet     = projet,
            titre      = request.POST['titre'],
            statut     = request.POST.get('statut',   'todo'),
            priorite   = request.POST.get('priorite', 'moyenne'),
            notes      = request.POST.get('notes', ''),
            date_debut = request.POST.get('date_debut') or None,
            date_fin   = request.POST.get('date_fin')   or None,
        )
        messages.success(request, 'Tâche ajoutée !')
        return redirect('detail_projet', id=projet_id)
    return render(request, 'projets/form_tache.html', {'projet': projet})


def supprimer_tache(request, id):
    tache = get_object_or_404(Tache, id=id)
    projet_id = tache.projet.id
    tache.delete()
    messages.success(request, 'Tâche supprimée.')
    return redirect('detail_projet', id=projet_id)