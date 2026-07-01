from django.http import HttpResponse
from rest_framework import mixins
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import User
from .serializes import UserSerializer
from django.shortcuts import get_object_or_404
class userListAPI(APIView):
    def get(self ,request):
        users=User.objects.all()
        users_serializer = UserSerializer(users, many=True)
        return Response(users_serializer.data, status=status.HTTP_200_OK)
class CreateUserAPI(APIView):
    def post(self, request):
        userSerializer = UserSerializer(data=request.data)
        if userSerializer.is_valid():
            userSerializer.save()
            return Response(data=userSerializer.data, status=status.HTTP_201_CREATED)
        else:
             return Response(data=userSerializer.errors, status=status.HTTP_400_BAD_REQUEST)

class usergetById(APIView):
    def get(self ,request ,pk):
        user = get_object_or_404(User, id=pk)
        user_serializer = UserSerializer(user)
        return Response(user_serializer.data, status=status.HTTP_200_OK)

