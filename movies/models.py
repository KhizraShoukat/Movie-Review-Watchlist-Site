from django.db import models


class Genre(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Cast(models.Model):
    name = models.CharField(max_length=200)
    profile_image = models.ImageField(upload_to='cast/', blank=True, null=True)

    def __str__(self):
        return self.name


class Movie(models.Model):
    
    
    title = models.CharField(max_length=255)
    description = models.TextField()

    poster = models.ImageField(upload_to='movie_posters/')

    release_date = models.DateField()

    genres = models.ManyToManyField(Genre)

    cast = models.ManyToManyField(Cast)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title