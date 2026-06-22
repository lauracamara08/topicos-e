from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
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
    if request.user.has_perm('unidades.add_unidade'):
        if request.method == 'POST':
            nome = request.POST.get('nome')
            endereco = request.POST.get('endereco')
            bairro = request.POST.get('bairro')
            cidade = request.POST.get('cidade')
            estado = request.POST.get('estado')
            cep = request.POST.get('cep')

            if not nome or not endereco or not bairro or not cidade or not cep:
                messages.error(request, "Todos os campos são obrigatórios.")
                return render(request, 'insert.html')

            Unidade.objects.create(nome=nome, endereco=endereco, bairro=bairro, cidade=cidade, cep=cep, estado=estado)

            return redirect('unidades_list')
        
        return render(request, 'insert.html')
    
    return redirect('dashboard')