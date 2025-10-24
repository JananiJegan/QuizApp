from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('', lambda request: redirect('api/')),  # redirects root URL to /api/
    path('api/', include('quizgen.urls')),
]
