from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import get_object_or_404, redirect, render

from .decorators import roles_required
from .forms import AdminUserForm, ProfileForm, RegisterForm
from .models import User


def register(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save(commit=False)
        user.role = User.Role.EMPLOYEE
        user.save()
        login(request, user)
        messages.success(request, "Welcome to Capacity Connect. Your employee account is ready.")
        return redirect("dashboard")
    return render(request, "accounts/register.html", {"form": form})


def profile(request):
    if not request.user.is_authenticated:
        return redirect("login")
    form = ProfileForm(request.POST or None, instance=request.user)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Your profile has been updated.")
        return redirect("profile")
    return render(request, "accounts/profile.html", {"form": form})


@roles_required("admin")
def user_list(request):
    users = User.objects.order_by("role", "username")
    return render(request, "accounts/user_list.html", {"users": users})


@roles_required("admin")
def user_create(request):
    form = AdminUserForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        if not user.has_usable_password():
            messages.warning(request, "Account created without a password; set one before the user signs in.")
        else:
            messages.success(request, "User account created.")
        return redirect("user_list")
    return render(request, "accounts/user_form.html", {"form": form, "title": "Create user"})


@roles_required("admin")
def user_edit(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    form = AdminUserForm(request.POST or None, instance=user)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "User account updated.")
        return redirect("user_list")
    return render(request, "accounts/user_form.html", {"form": form, "title": "Edit user"})
