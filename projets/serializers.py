from rest_framework import serializers
from .models import Projet, Tache


class TacheSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Tache
        fields = '__all__'


class ProjetSerializer(serializers.ModelSerializer):
    taches = TacheSerializer(many=True, read_only=True)

    class Meta:
        model  = Projet
        fields = '__all__'