from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Transacao
from .serializers import TransacaoSerializer

@api_view(['GET', 'POST'])
def listar_ou_criar_transacoes(request):
    if request.method == 'GET':
        transacoes = Transacao.objects.all()
        serializer = TransacaoSerializer(transacoes, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = TransacaoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def detalhe_transacao(request, id):
    try:
        transacao = Transacao.objects.get(id=id)
    except Transacao.DoesNotExist:
        return Response({'erro': 'Transação não encontrada'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = TransacaoSerializer(transacao)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = TransacaoSerializer(transacao, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'PATCH':
        serializer = TransacaoSerializer(transacao, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        transacao.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['GET'])
def transacoes_pendentes(request):
    transacoes = Transacao.objects.filter(status='PENDENTE')
    serializer = TransacaoSerializer(transacoes, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def transacoes_pagas(request):
    transacoes = Transacao.objects.filter(status='PAGO')
    serializer = TransacaoSerializer(transacoes, many=True)
    return Response(serializer.data)