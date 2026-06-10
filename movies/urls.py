from django.urls import path
from .views import movie_list, movie_detail
from . import views
app_name = 'movies'


urlpatterns = [
    path('', views.movie_list, name='list'),
    path('<int:id>/', views.movie_detail, name='movie_detail')
    
]