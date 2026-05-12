from django.db import models


class Projet(models.Model):
    STATUT_CHOICES = [
        ('actif',   'Actif'),
        ('archivé', 'Archivé'),
    ]

    nom         = models.CharField(max_length=150)
    description = models.TextField(blank=True, null=True)
    statut      = models.CharField(max_length=20, choices=STATUT_CHOICES, default='actif')
    date_debut  = models.DateField(blank=True, null=True)
    date_fin    = models.DateField(blank=True, null=True)
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'projets'
        ordering = ['-created_at']

    def __str__(self):
        return self.nom


class Tache(models.Model):
    STATUT_CHOICES = [
        ('todo',      'Todo'),
        ('en cours',  'En cours'),
        ('terminé',   'Terminé'),
    ]
    PRIORITE_CHOICES = [
        ('basse',   'Basse'),
        ('moyenne', 'Moyenne'),
        ('haute',   'Haute'),
    ]

    projet     = models.ForeignKey(Projet, on_delete=models.CASCADE, related_name='taches')
    titre      = models.CharField(max_length=200)
    statut     = models.CharField(max_length=20, choices=STATUT_CHOICES, default='todo')
    priorite   = models.CharField(max_length=20, choices=PRIORITE_CHOICES, default='moyenne')
    notes      = models.TextField(blank=True, null=True)
    date_debut = models.DateField(blank=True, null=True)
    date_fin   = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'taches'
        ordering = ['date_fin']

    def __str__(self):
        return self.titre