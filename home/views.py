import os
import requests
from django.shortcuts import render, redirect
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
    error_message = None

    if request.method == 'POST':
        form = ContactFrom(request.POST)

        if form.is_valid():
            access_key = os.environ.get('WEB3FORMS_ACCESS_KEY')

            if not access_key:
                error_message = 'Service configuration error. Please try again later.'
            else:
                payload = {
                    'access_key': access_key,
                    'name': form.cleaned_data.get('name', ''),
                    'email': form.cleaned_data.get('email', ''),
                    'subject': form.cleaned_data.get('subject', 'New Portfolio Message'),
                    'message': form.cleaned_data.get('message', ''),
                }
                headers = {
                    'Content-Type': 'application/json',
                    'Accept': 'application/json',
                    'User-Agent': 'Mozilla/5.0',
                }
                try:
                    response = requests.post(
                        'https://api.web3forms.com/submit',
                        json=payload,
                        headers=headers,
                        timeout=10,
                    )
                    try:
                        result = response.json()
                    except ValueError:
                        error_message = f'API returned status {response.status_code}.'
                    else:
                        if response.status_code == 200 and result.get('success'):
                            return redirect('home')
                        error_message = result.get(
                            'message',
                            f'Unable to send your message right now (status {response.status_code}).',
                        )
                except requests.RequestException as exc:
                    error_message = f'Network error while sending your message: {exc}'
    else:
        form = ContactFrom()

    return render(
        request,
        'home/contact.html',
        {'form': form, 'error_message': error_message},
    )