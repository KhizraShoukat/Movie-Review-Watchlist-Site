from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Watchlist
from movies.models import Movie


@login_required
def toggle_watchlist(request, movie_id):

    movie = get_object_or_404(Movie, id=movie_id)

    watch_item = Watchlist.objects.filter(
        user=request.user,
        movie=movie
    )

    if watch_item.exists():
        watch_item.delete()
    else:
        Watchlist.objects.create(
            user=request.user,
            movie=movie
        )

    return redirect('movies:movie_detail', id=movie.id)

@login_required
def my_watchlist(request):

    movies = Watchlist.objects.filter(
        user=request.user
    ).select_related('movie')

    return render(
        request,
        'watchlist.html',
        {'movies': movies}
    )