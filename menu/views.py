from django.views.generic import ListView, DetailView
from .models import Producto

class ProductoListView(ListView):
    model = Producto
    template_name = 'menu/producto_list.html'
    context_object_name = 'productos'

class ProductoDetailView(DetailView):
    model = Producto
    template_name = 'menu/producto_detail.html'
    context_object_name = 'producto'
