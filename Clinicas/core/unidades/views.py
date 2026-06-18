from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Unidade

@login_required(login_url='/accounts/login/')
def index(request):
    if request.user.has_perm('unidades.view_unidade'):
        unidades = Unidade.objects.all()

        context = {'unidades': unidades}

        return render(request, 'unidades.html', context)
    
    return redirect('dashboard')

@login_required(login_url='accounts/login')
def form_insert(request):
    if request.user.has_perm('unidades.view_unidade'):
        return render(request, 'insert.html')
    
    return redirect('dashboard')