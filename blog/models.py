from django.db import models
from django.contrib.auth.models import User

class Page(models.Model):
    """
    Modelo que representa una página o entrada de blog.
    """

    title = models.CharField(max_length=200)              # Título de la página
    subtitle = models.CharField(max_length=300)           # Subtítulo o descripción corta
    content = models.TextField()                          # Contenido enriquecido (texto largo)
    image = models.ImageField(upload_to="page_images/")   # Imagen subida por el usuario
    created_at = models.DateField(auto_now_add=True)      # Fecha de creación automática
    author = models.ForeignKey(User, on_delete=models.CASCADE)  # Autor de la página

    def __str__(self):
        return self.title
