from django.urls import path
from . import views
urlpatterns = [path('generate/', views.generate_quiz, name='generate_quiz'), path('history/', views.history, name='history'), path('article/<int:pk>/', views.article_detail, name='article_detail')]
