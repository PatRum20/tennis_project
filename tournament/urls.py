from django.urls import path
from . import views

urlpatterns = [
    path('', views.tournament_list, name='tournament_list'),  # lista turniejów
    path('tournament/<int:pk>/', views.tournament_detail, name='tournament_detail'),  # szczegóły turnieju
]
