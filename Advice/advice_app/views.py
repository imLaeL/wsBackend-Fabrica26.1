import requests
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from .models import Categoria, Advice
from .forms import CategoriaForm, AdviceForm

class CategoriaListView(ListView):
    model = Categoria
    template_name = 'categorias/lista.html'
    context_object_name = 'categorias'

class CategoriaCreateView(CreateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'categorias/form.html'
    success_url = reverse_lazy('categoria-lista')

class CategoriaUpdateView(UpdateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'categorias/form.html'
    success_url = reverse_lazy('categoria-lista')

class CategoriaDeleteView(DeleteView):
    model = Categoria
    template_name = 'categorias/confirmar_exclusao.html'
    success_url = reverse_lazy('categoria-lista')


class AdviceCreateFromExternalView(CreateView):
    model = Advice
    form_class = AdviceForm
    template_name = 'advices/gerar_conselho.html'
    success_url = reverse_lazy('categoria-lista')

    def form_valid(self, form):
        response = requests.get('https://api.adviceslip.com/advice')
        data = response.json()['slip']
        form.instance.texto = data['advice']
        form.instance.identificador_api = data['id']
        
        return super().form_valid(form)