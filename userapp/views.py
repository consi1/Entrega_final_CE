from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('userapp:login')
    else:
        form = UserCreationForm()
    return render(request, 'userapp/signup.html', {'form': form})

@login_required
def profile_view(request):
    return render(request, 'userapp/profile.html')

@login_required
def edit_profile_view(request):
    # Aquí pondrías el formulario para editar datos del usuario
    return render(request, 'userapp/edit_profile.html')

