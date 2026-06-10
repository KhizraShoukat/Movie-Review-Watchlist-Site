from django.shortcuts import render, redirect, get_object_or_404
from .forms import ReviewForm
from .models import Review
from movies.models import Movie

def add_review(request, movie_id):

    movie = get_object_or_404(Movie, id=movie_id)

    if request.method == 'POST':

        form = ReviewForm(request.POST)

        if form.is_valid():

            review = form.save(commit=False)
            review.user = request.user
            review.movie = movie
            review.save()

            return redirect('movies:movie_detail', id=movie.id)
    else:
        form = ReviewForm()

    return render(request, 'add_review.html', {'form': form})



# from django.db.models import Avg

# movie = Movie.objects.annotate(
#     avg_rating=Avg('review__rating')
# )