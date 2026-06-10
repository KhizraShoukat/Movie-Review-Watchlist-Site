from django.shortcuts import render, get_object_or_404
from django.db.models import Avg
from watchlist.models import Watchlist
from .models import Movie


def movie_list(request):

    movies = Movie.objects.all()

    context = {
        'movies': movies
    }

    return render(request, 'movie_list.html', context)


from django.shortcuts import render, get_object_or_404
from .models import Movie
from reviews.models import Review
from watchlist.models import Watchlist


def movie_detail(request, id):

    movie = get_object_or_404(Movie, id=id)

    reviews = Review.objects.filter(movie=movie)

    # WATCHLIST CHECK
    is_in_watchlist = False

    if request.user.is_authenticated:
        is_in_watchlist = Watchlist.objects.filter(
            user=request.user,
            movie=movie
        ).exists()

    return render(request, 'movie_detail.html', {
        'movie': movie,
        'reviews': reviews,
        'is_in_watchlist': is_in_watchlist,
    })