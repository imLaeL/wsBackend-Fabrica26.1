from django.db import models
import uuid

class Categoria(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)
    cor_etiqueta = models.CharField(max_length=7, default="#ffffff") # Ex: Hexadecimal
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome

class Advice(models.Model):
    texto = models.TextField()
    identificador_api = models.IntegerField()
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='conselhos')
    data_importacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Conselho {self.identificador_api}"