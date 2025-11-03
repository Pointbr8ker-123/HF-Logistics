from django.shortcuts import render
from django.conf import settings


def dashboard(request):
    context = {
        'MEDIA_URL': settings.MEDIA_URL,
    }
    return render(request, 'dashboard/dashboard.html', context)
