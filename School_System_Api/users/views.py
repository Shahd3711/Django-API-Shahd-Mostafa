from django.shortcuts import render
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny , IsAuthenticated
from rest_framework.decorators import api_view
from .serializers import UserSerializer
from rest_framework import status
from django.contrib.auth.models import User
from rest_framework.response import Response
from django.contrib.auth import authenticate
from rest_framework.decorators import permission_classes 
@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
  user = UserSerializer(data=request.data)
  if user.is_valid():
    saved_user = user.save() 
    token, created = Token.objects.get_or_create(user=saved_user)
    return Response({'token': token.key} , status=status.HTTP_201_CREATED)
  else:
    return Response(user.errors, status=status.HTTP_400_BAD_REQUEST)
@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
  username = request.data.get('username')
  password = request.data.get('password')
  user = authenticate(username = username , password = password)
  if user:
    token, created = Token.objects.get_or_create(user=user)
    return Response({'token': token.key} , status=status.HTTP_200_OK)
  else:
    return Response({"message":"Wrong Credentials"} , status= status.HTTP_400_BAD_REQUEST)
@api_view(['POST']) 
@permission_classes([IsAuthenticated])
def logout(request):
  request.user.auth_token.delete()
  return Response({"message":"Logged Out"} , status= status.HTTP_200_OK)