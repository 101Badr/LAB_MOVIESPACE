from django.shortcuts import render, get_object_or_404 , redirect
from django.db.models import Count
from .models import Actor
from .forms import ActorForm
from django.core.paginator import Paginator
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied


def all_actors(request):

    actors = Actor.objects.annotate(
        movie_count=Count("movies")
    ).order_by("name")

    q = request.GET.get("q", "")

    if q:
        actors = actors.filter(name__icontains=q)

    paginator = Paginator(actors, 6)
    page_obj = paginator.get_page(request.GET.get("page"))

    context = {
        "actors": page_obj,
        "page_obj": page_obj,
        "q": q,
    }

    return render(request, "actors/all_actors.html", context)


def actor_detail(request, actor_id):

    actor = get_object_or_404(Actor, id=actor_id)

    movies = actor.movies.all().order_by("-release_year")

    context = {
        "actor": actor,
        "movies": movies,
    }

    return render(request, "actors/actor_detail.html", context)
@login_required
def add_actor(request):
    if not request.user.has_perm('actors.add_actor'):
        raise PermissionDenied

    if request.method == "POST":

        form = ActorForm(request.POST, request.FILES)

        if form.is_valid():
            actor = form.save()
            messages.success(request, "Actor added successfully.")
            return redirect("actor_detail", actor_id=actor.id)

    else:
        form = ActorForm()

    context = {
        "form": form,
        "page_title": "Add Actor",
        "button_text": "Add Actor",
    }

    return render(request, "actors/actor_form.html", context)

@login_required
def edit_actor(request, actor_id):
    if not request.user.has_perm('actors.change_actor'):
        raise PermissionDenied

    actor = get_object_or_404(Actor, id=actor_id)

    if request.method == "POST":

        form = ActorForm(
            request.POST,
            request.FILES,
            instance=actor
        )

        if form.is_valid():
            form.save()
            messages.success(request, "Actor updated successfully.")
            return redirect("actor_detail", actor_id=actor.id)

    else:
        form = ActorForm(instance=actor)

    context = {
        "form": form,
        "actor": actor,
        "page_title": "Edit Actor",
        "button_text": "Save Changes",
    }

    return render(request, "actors/actor_form.html", context)

@login_required
def delete_actor(request, actor_id):
    if not request.user.has_perm('actors.delete_actor'):
        raise PermissionDenied

    actor = get_object_or_404(Actor, id=actor_id)

    if request.method == "POST":
        actor.delete()
        messages.success(request, "Actor deleted successfully.")
        return redirect("all_actors")

    return render(
        request,
        "actors/delete_actor.html",
        {"actor": actor}
    )