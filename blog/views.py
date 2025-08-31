from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Page
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin  # Para proteger algunas vistas

# Listado de páginas
class PageListView(ListView):
    model = Page
    template_name = 'blog/page_list.html'  # Template que crearemos
    context_object_name = 'pages'

    def get_queryset(self):
        # Retorna las páginas ordenadas por fecha de creación descendente
        return Page.objects.order_by('-created_at')

# Detalle de página
class PageDetailView(DetailView):
    model = Page
    template_name = 'blog/page_detail.html'
    context_object_name = 'page'

# Crear página (requiere login)
class PageCreateView(LoginRequiredMixin, CreateView):
    model = Page
    template_name = 'blog/page_form.html'
    fields = ['title', 'subtitle', 'content', 'image']
    success_url = reverse_lazy('blog:page_list')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

# Editar página (requiere login)
class PageUpdateView(LoginRequiredMixin, UpdateView):
    model = Page
    template_name = 'blog/page_form.html'
    fields = ['title', 'subtitle', 'content', 'image']
    success_url = reverse_lazy('blog:page_list')

# Borrar página (requiere login)
class PageDeleteView(LoginRequiredMixin, DeleteView):
    model = Page
    template_name = 'blog/page_confirm_delete.html'
    success_url = reverse_lazy('blog:page_list')

from django.shortcuts import render

def home(request):
    return render(request, 'blog/home.html')

from django.shortcuts import render

def about(request):
    return render(request, 'blog/about.html')

