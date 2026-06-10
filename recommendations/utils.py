# recommendations/utils.py
from collections import Counter
from reviews.models import Review
from movies.models import Movie
def get_user_recommendations(user):

    # Step 1: user ki movies
    user_movies = Review.objects.filter(user=user).values_list('movie', flat=True)

    # Step 2: similar users (who watched same movies)
    similar_users = Review.objects.filter(
        movie__in=user_movies
    ).exclude(user=user).values_list('user', flat=True).distinct()

    # Step 3: recommended movies from those users
    recommended_movies = Review.objects.filter(
        user__in=similar_users
    ).exclude(
        movie__in=user_movies
    ).values_list('movie', flat=True)

    # Step 4: count frequency
    movie_counter = Counter(recommended_movies)

    top_movie_ids = [movie_id for movie_id, count in movie_counter.most_common(6)]

    return Movie.objects.filter(id__in=top_movie_ids)