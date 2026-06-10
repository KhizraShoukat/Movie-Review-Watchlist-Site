from django.urls import path
from . import views

app_name = 'watchlist'

urlpatterns = [
    path('', views.my_watchlist, name='my_watchlist'),
    path('toggle/<int:movie_id>/', views.toggle_watchlist, name='toggle_watchlist'),
]