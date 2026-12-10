from django.shortcuts import render, redirect
from django.db.models import Count
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction

from movies.models import Movie, Review
from actors.models import Actor
from .models import Profile
from .forms import UserUpdateForm, ProfileUpdateForm
from django.shortcuts import get_object_or_404
from .forms import ReviewUpdateForm
from django.views.decorators.http import require_POST
def home(request):

    recent_movies = Movie.objects.order_by("-release_year")[:4]

    top_actors = Actor.objects.annotate(
        movie_count=Count("movies")
    ).order_by("-movie_count")[:4]

    latest_reviews = Review.objects.order_by("-created_at")[:3]

    context = {
        "recent_movies": recent_movies,
        "top_actors": top_actors,
        "latest_reviews": latest_reviews,
    }

    return render(request, "main/home.html", context)

def register(request):

    if request.method == "POST":

        form = UserCreationForm(request.POST)

        if form.is_valid():
            with transaction.atomic():
                user = form.save()
                Profile.objects.create(user=user)

            messages.success(
                request,
                "Account created successfully. Please log in."
            )

            return redirect("login")

    else:
        form = UserCreationForm()

    return render(
        request,
        "main/register.html",
        {"form": form}
    )

@login_required
def profile_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    reviews = Review.objects.filter(
        user=request.user
    ).select_related("movie").order_by("-created_at")

    return render(request, "main/profile.html", {
        "profile": profile,
        "reviews": reviews,
        "reviews_count": reviews.count()
    })

@login_required
def edit_profile(request):
    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == "POST":

        user_form = UserUpdateForm(
            request.POST,
            instance=request.user
        )

        profile_form = ProfileUpdateForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if user_form.is_valid() and profile_form.is_valid():

            with transaction.atomic():
                user_form.save()
                profile_form.save()

            messages.success(request, "Profile updated successfully!")

            return redirect("profile")

    else:

        user_form = UserUpdateForm(
            instance=request.user
        )

        profile_form = ProfileUpdateForm(
            instance=profile
        )

    return render(request, "main/edit_profile.html", {
        "user_form": user_form,
        "profile_form": profile_form
    })
@login_required
def edit_review(request, review_id):

    review = get_object_or_404(
        Review,
        id=review_id,
        user=request.user
    )

    if request.method == "POST":

        form = ReviewUpdateForm(
            request.POST,
            instance=review
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Review updated successfully!"
            )

            return redirect("profile")

    else:
        form = ReviewUpdateForm(instance=review)

    return render(request, "main/edit_review.html", {
        "form": form,
        "review": review
    })

@login_required
@require_POST
def delete_review(request, review_id):

    review = get_object_or_404(
        Review,
        id=review_id,
        user=request.user
    )

    review.delete()

    messages.success(
        request,
        "Review deleted successfully!"
    )

    return redirect("profile")

@login_required
def favorites_view(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    movies = profile.favorite_movies.all().order_by("title")

    return render(request, "main/favorites.html", {
        "movies": movies,
        "favorites_count": movies.count()
    })


@login_required
@require_POST
def add_favorite(request, movie_id):

    movie = get_object_or_404(Movie, id=movie_id)

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    profile.favorite_movies.add(movie)

    messages.success(request, "Movie added to favorites!")

    return redirect("favorites")


@login_required
@require_POST
def remove_favorite(request, movie_id):

    movie = get_object_or_404(Movie, id=movie_id)

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    profile.favorite_movies.remove(movie)

    messages.success(request, "Movie removed from favorites!")

    return redirect("favorites")
