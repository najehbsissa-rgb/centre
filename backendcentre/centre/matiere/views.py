from django.http import HttpResponse
from rest_framework import mixins
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Matiere
from .serializes import MatiereSerializer
from django.shortcuts import get_object_or_404
class matiereListAPI(APIView):
    def get(self ,request):
        matieres=Matiere.objects.all()
        matiereserializer = MatiereSerializer(matieres, many=True)
        return Response(matiereserializer.data, status=status.HTTP_200_OK)
class CreateMatiereAPI(APIView):
    def post(self, request):
        print(request.data)
        serializer = MatiereSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(data=serializer.data, status=status.HTTP_201_CREATED)
        else:
             return Response(data=MatiereSerializer.errors, status=status.HTTP_400_BAD_REQUEST)

class matieregetById(APIView):
    def get(self ,request ,pk):
        matiere = get_object_or_404(User, id=pk)
        matiere_serializer = MatiereSerializer(matiere)
        return Response(matiere_serializer.data, status=status.HTTP_200_OK)
class matiereUpdate(APIView):
    def patch(self,request,pk):
        matiere= get_object_or_404(Matiere, id=pk)
        if matiere:
            serializer=MatiereSerializer(matiere,data=request.data , partial=True)
            if serializer.is_valid():

                        serializer.save()
                        return Response(serializer.data,status=status.HTTP_200_OK)
        else:
             return Response(status=status.HTTP_400_BAD_REQUEST)


    def put(self,request,pk):
        matiere= get_object_or_404(Matiere, id=pk)
        if matiere:
                        serializer = MatiereSerializer( matiere ,data=request.data )
                        if serializer.is_valid():

                            serializer.save()
                            return Response(serializer.data,status=status.HTTP_200_OK)
        else:
              return Response(status=status.HTTP_400_BAD_REQUEST)



class matiereDelete(APIView):
    def delete(self,request,pk):
                    matiere = get_object_or_404(Matiere, id=pk)
                    matiere.delete()
        
                    return Response(
                        {"msg": "Le matiere a été supprimé avec succès."}, 
                        status=status.HTTP_200_OK # Le statut HTTP doit être passé dans l'argument 'status' de Response
                    )


    

            

# # Create your views here.
