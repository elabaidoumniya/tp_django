from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Projet, Tache
from .serializers import ProjetSerializer, TacheSerializer


# ── Projets ──────────────────────────────────────────────────────────────────

@api_view(['GET', 'POST'])
def api_projets(request):
    if request.method == 'GET':
        projets = Projet.objects.all()
        return Response(ProjetSerializer(projets, many=True).data)

    elif request.method == 'POST':
        serializer = ProjetSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def api_projet_detail(request, id):
    try:
        projet = Projet.objects.get(id=id)
    except Projet.DoesNotExist:
        return Response({'message': 'Introuvable'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        return Response(ProjetSerializer(projet).data)

    elif request.method == 'PUT':
        serializer = ProjetSerializer(projet, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        projet.delete()
        return Response({'message': 'Supprimé'}, status=status.HTTP_204_NO_CONTENT)


# ── Tâches ───────────────────────────────────────────────────────────────────

@api_view(['GET', 'POST'])
def api_taches(request):
    if request.method == 'GET':
        taches = Tache.objects.all()
        return Response(TacheSerializer(taches, many=True).data)

    elif request.method == 'POST':
        serializer = TacheSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def api_tache_detail(request, id):
    try:
        tache = Tache.objects.get(id=id)
    except Tache.DoesNotExist:
        return Response({'message': 'Introuvable'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        return Response(TacheSerializer(tache).data)

    elif request.method == 'PUT':
        serializer = TacheSerializer(tache, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        tache.delete()
        return Response({'message': 'Supprimé'}, status=status.HTTP_204_NO_CONTENT)