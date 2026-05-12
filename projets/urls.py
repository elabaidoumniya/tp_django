from django.urls import path
from . import views
from . import api_views

urlpatterns = [
    # ── Pages HTML ──────────────────────────────
    path('',                               views.liste_projets,    name='liste_projets'),
    path('<int:id>/',                      views.detail_projet,    name='detail_projet'),
    path('nouveau/',                       views.creer_projet,     name='creer_projet'),
    path('<int:id>/modifier/',             views.modifier_projet,  name='modifier_projet'),
    path('<int:id>/supprimer/',            views.supprimer_projet, name='supprimer_projet'),
    path('<int:projet_id>/taches/nouveau/',views.creer_tache,      name='creer_tache'),
    path('taches/<int:id>/supprimer/',     views.supprimer_tache,  name='supprimer_tache'),

    # ── API REST ─────────────────────────────────
    path('api/projets/',              api_views.api_projets,       name='api_projets'),
    path('api/projets/<int:id>/',     api_views.api_projet_detail, name='api_projet_detail'),
    path('api/taches/',               api_views.api_taches,        name='api_taches'),
    path('api/taches/<int:id>/',      api_views.api_tache_detail,  name='api_tache_detail'),
]