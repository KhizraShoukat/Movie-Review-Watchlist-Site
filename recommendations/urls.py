from django.urls import path
from .views import recommended_movies

urlpatterns = [

    path(
        '',
        recommended_movies,
        name='recommendations'
    ),

]