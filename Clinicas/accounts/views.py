from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.contrib.auth import authenticate, login, logout

User = get_user_model()

@require_http_methods(["GET", "POST"])
def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username = username, password = password)
        print(user)

        if user is not None:
            login(request, user)
            return redirect("dashboard")
        else:
            messages.error(request, "Usuario ou senha inválidos.")

    return render(request, "login.html")

@require_http_methods(["GET", "POST"])
def logout_view(request):
    logout(request)
    return redirect("login")

@require_http_methods(["GET", "POST"])
def register_view(request):
    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")
        telefone = request.POST.get("telefone")
        email = request.POST.get("email")

        if not username or not password or not email or not telefone:
            messages.error(request, "Todos os campos são obrigatórios.")
            return redirect("register")
        
        if User.objects.filter(username = username).exists():
            messages.error(request, "Usuário já existe.")
            return redirect("register")
        
        User.objects.create_user(
            username=username,
            password=password,
            telefone=telefone,
            email=email
        )

        messages.success(request, "Usuário criado com sucesso!")
        return redirect("login")
    
    return render(request, "register.html")


