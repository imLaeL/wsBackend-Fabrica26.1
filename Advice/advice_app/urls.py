from django.urls import path
from . import views

urlpatterns = [
    path('categorias/', views.CategoriaListView.as_view(), name='categoria-lista'),
    path('categorias/nova/', views.CategoriaCreateView.as_view(), name='categoria-criar'),
    path('categorias/editar/<int:pk>/', views.CategoriaUpdateView.as_view(), name='categoria-editar'),
    path('categorias/deletar/<int:pk>/', views.CategoriaDeleteView.as_view(), name='categoria-deletar'),
    
    path('conselho/novo/', views.AdviceCreateFromExternalView.as_view(), name='advice-gerar'),
]