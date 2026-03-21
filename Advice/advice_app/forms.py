from django import forms
from .models import Categoria, Advice

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nome', 'descricao']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Carreira'}),
            'descricao': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class AdviceForm(forms.ModelForm):
    class Meta:
        model = Advice
        fields = ['categoria']
        widgets = {
            'categoria': forms.Select(attrs={'class': 'form-select'}),
        }