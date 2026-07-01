from django.contrib import admin
from django.urls import path
from .views import matiereListAPI,CreateMatiereAPI,matieregetById,matiereUpdate,matiereDelete


urlpatterns = [
path('matiere-list/' ,matiereListAPI.as_view()),
path('matiere-create',CreateMatiereAPI.as_view() , name="create matiere"),
path('matiere-detail/<int:pk>',matieregetById.as_view() , name="detail matiere"),
path('matiere-update/<int:pk>',matiereUpdate.as_view() , name="update matiere"),
path('matiere-delete/<int:pk>',matiereDelete.as_view() , name="delete matiere")



]