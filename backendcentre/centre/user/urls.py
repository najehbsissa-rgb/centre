from django.contrib import admin
from django.urls import path
from .views import userListAPI,CreateUserAPI,usergetById

urlpatterns = [
path('user-list/' ,userListAPI.as_view),
path('user-create',CreateUserAPI.as_view() , name="create user"),
path('user-detail/<int:pk>',usergetById.as_view() , name="detail user"),


]