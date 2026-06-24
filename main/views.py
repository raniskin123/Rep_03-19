from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import render
from .models import Profile


def index(request):
    return render(request, 'index.html')


@login_required
def profile(request, uid=None):
    if uid is not None and uid != request.user.id:
        return HttpResponseForbidden('Доступ к чужому профилю запрещён')

    profile_obj, _ = Profile.objects.get_or_create(
        user=request.user,
        defaults={'private_note': 'Личная заметка текущего пользователя'},
    )
    return render(request, 'index.html', {'profile': profile_obj})
