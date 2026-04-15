from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('path/', views.path_view),
    path('longest/', views.longest_view),
    path('shortest/', views.shortest_view),
    path('create/', views.create_node),
]