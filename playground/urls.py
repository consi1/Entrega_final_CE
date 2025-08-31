from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),

    # Home y About -> buscan templates/home.html y templates/about.html
    path("", TemplateView.as_view(template_name="home.html"), name="home"),
    path("about/", TemplateView.as_view(template_name="about.html"), name="about"),

    # Pages (blog)
    path("pages/", include(("blog.urls", "blog"), namespace="blog")),

    # Signup en tu app userapp
    path("user/", include("userapp.urls")),

    # Login/Logout (Django)
    path("accounts/", include("django.contrib.auth.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
