from django.urls import path
from .views import quiz, resposta

urlpatterns = [
    path('quiz/', quiz, name="quiz" ),
    path('resposta/', resposta, name="resposta"),
]
