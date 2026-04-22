from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Route


# ---------------- INDEX ----------------
def index(request):
    routes = Route.objects.select_related('origin', 'destination').all()
    return render(request, "routes/index.html", {
        "routes": routes
    })


# ---------------- REGISTER ----------------
def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    else:
        form = UserCreationForm()

    return render(request, "registration/register.html", {
        "form": form
    })


# ---------------- BOOK ----------------
@login_required
def book_route(request, route_id):
    if request.method == "POST":
        route = get_object_or_404(Route, id=route_id)

        # منع التكرار (مهم جداً)
        if request.user not in route.passengers.all():
            route.passengers.add(request.user)

    return redirect('index')


# ---------------- UNBOOK ----------------
@login_required
def unbook_route(request, route_id):
    if request.method == "POST":
        route = get_object_or_404(Route, id=route_id)

        if request.user in route.passengers.all():
            route.passengers.remove(request.user)

    return redirect('index')