import os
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
    form = ContactFrom()
    access_key = os.environ.get('WEB3FORMS_ACCESS_KEY', '')
    return render(
        request,
        'home/contact.html',
        {
            'form': form,
            'web3forms_access_key': access_key,
            'error_message': None,
        },
    )