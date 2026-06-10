from django.shortcuts import render
from django.shortcuts import render
from .utils import get_user_recommendations
from django.contrib.auth.decorators import login_required

@login_required
def recommended_movies(request):

    movies = get_user_recommendations(
        request.user
    )

    return render(
        request,
        'recommendations.html',
        {'movies': movies}
    )
