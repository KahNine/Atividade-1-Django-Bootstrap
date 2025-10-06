from django.shortcuts import render, redirect
from django.contrib.auth.models import User, Group
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from .models import Pessoa, Endereco 


def tela_de_login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        senha = request.POST.get('senha')

        user = authenticate(request, username=email, password=senha)
        
        if user is not None:
            auth_login(request, user)
            
            
            if user.groups.filter(name='Gerente').exists():
                return redirect('pagina_gerencia')
            elif user.groups.filter(name='Administrador').exists():
                return redirect('pagina_administrador')
            elif user.groups.filter(name='Comum').exists():
                return redirect('pagina_comum')
            else:
                
                return redirect('home')

        else:
            return render(request, 'login.html', {'error': 'Usuário ou senha inválidos'})

    return render(request, 'login.html')


def cadastro(request):
    if request.method == 'POST':
        
        nome = request.POST.get('nome'); cpf = request.POST.get('cpf')
        email = request.POST.get('email'); senha = request.POST.get('senha')
        confirma_senha = request.POST.get('confirma_senha')
        data_nascimento = request.POST.get('data_nascimento'); rg = request.POST.get('rg')
        
        # Captura de dados de Endereco
        telefone = request.POST.get('telefone'); endereco_rua = request.POST.get('endereco_rua')
        bairro = request.POST.get('bairro'); cep = request.POST.get('cep')
        cidade = request.POST.get('cidade'); estado = request.POST.get('estado')

        if senha != confirma_senha:
            return render(request, 'cadastro.html', {'error': 'As senhas não coincidem.'})

        try:
            
            user = User.objects.create_user(username=email, password=senha)
            user.save()
            
            
            endereco_obj = Endereco.objects.create(
                rua=endereco_rua, numero=request.POST.get('numero'), bairro=bairro,
                cidade=cidade, estado=estado, cep=cep
            )

            
            Pessoa.objects.create(
                usuario=user,
                endereco=endereco_obj,
                Nome=nome, CPF=cpf, Email=email, Telefone=telefone,
                Data_de_nascimento=data_nascimento, RG=rg
            )
        except Exception as e:
            return render(request, 'cadastro.html', {'error': 'Ocorreu um erro no cadastro. Verifique os dados.'})

        return redirect('login')

    return render(request, 'cadastro.html')


def logout_view(request):
    auth_logout(request)
    return redirect('login')



def perfil(request):
    if request.user.is_authenticated:
        try:
            pessoa = Pessoa.objects.get(Email=request.user.email)
            context = {
                'pessoa': pessoa
            }
            return render(request, 'perfil.html', context)
        except Pessoa.DoesNotExist:
            
            return redirect('home')

    return redirect('login')


def listar_pessoas(request):
    pessoas = Pessoa.objects.all()
    context = {
        'pessoas': pessoas
    }
    return render(request, 'listar_pessoas.html', context)


def home(request):
    return render(request, 'home.html')

def recuperar_senha(request):
    return render(request, 'recuperar_senha.html')

def pagina_gerencia(request):
    return render(request, 'pagina_gerencia.html') 

def pagina_administrador(request):
    return render(request, 'pagina_administrador.html')

def pagina_comum(request):
    return render(request, 'pagina_comum.html')