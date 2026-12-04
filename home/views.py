import os
from django.http import JsonResponse
from django.shortcuts import render
from .forms import ContactFrom
from .models import Skill, Project, Education


def home(request):
    skills = Skill.objects.all()
    projects = Project.objects.all()
    education = Education.objects.all()
    return render(
        request,
        'home/index.html',
        {'skills': skills, 'projects': projects, 'education': education},
    )


def contact_view(request):
    if request.method == 'POST':
        form = ContactFrom(request.POST)
        if form.is_valid():
            form.save()
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'saved': True})
        elif request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'saved': False, 'errors': form.errors}, status=400)
    else:
        form = ContactFrom()

    return render(
        request,
        'home/contact.html',
        {
            'form': form,
            'error_message': None,
            'web3forms_access_key': os.environ.get('WEB3FORMS_ACCESS_KEY', '').strip(),
        },
    )