from django.db import models
from django.contrib.auth.models import User


class Endereco(models.Model):
    rua = models.CharField(max_length=200)
    numero = models.CharField(max_length=10)
    bairro = models.CharField(max_length=100)
    cidade = models.CharField(max_length=100)
    estado = models.CharField(max_length=50)
    cep = models.CharField(max_length=9)

    def __str__(self):
        return f"{self.rua}, {self.numero}, {self.cidade}"

class Post(models.Model):
    titulo = models.CharField(max_length=200)
    conteudo = models.TextField()
    data_criacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo


class Pessoa(models.Model):
    
    endereco = models.OneToOneField(Endereco, on_delete=models.CASCADE, null=True)
    
    Nome = models.CharField(max_length=100)
    CPF = models.CharField(max_length=14, unique=True)
    Email = models.EmailField(unique=True)
    Telefone = models.CharField(max_length=15)
    Data_de_nascimento = models.DateField()
    RG = models.CharField(max_length=12, unique=True)
    
    def __str__(self):
        return self.Nome