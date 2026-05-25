from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class Usuario(AbstractUser):

    TIPO_USUARIO = (
        ('ADM_GERAL', 'Administrador Geral'), 
        ('ADM_UNIDADE', 'Administrador Unidade'), 
        ('ATENDENTE', 'Atendente'),
        ('MEDICO', 'Medico'),
        ('PACIENTE', 'Paciente'),
    )

    tipo = models.CharField(
        max_length=50,
        choices=TIPO_USUARIO,
        default='PACIENTE'
    )

    telefone = models.CharField(max_length=20)

    def __str__(self):
        return self.username