from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to="profiles/", blank=True)
    bio = models.TextField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    birth_date = models.DateField(null=True, blank=True)
    favorite_movies = models.ManyToManyField(
    "movies.Movie",
    blank=True,
    related_name="favorited_by"
)

    def __str__(self):
        return self.user.username