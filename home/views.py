import os
import requests
from django.shortcuts import render, redirect
from .forms import ContactFrom
from .models import Skill, Project, Education


# Create your views here.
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
                error_message = 'Server configuration error: access key missing.'
            else:
                payload = {
                    'access_key': access_key,
                    'name': form.cleaned_data.get('name', ''),
                    'email': form.cleaned_data.get('email', ''),
                    'message': form.cleaned_data.get('message', ''),
                }
                try:
                    response = requests.post(
                        'https://api.web3forms.com/submit',
                        data=payload,
                        timeout=10,
                    )
                    result = response.json()
                    if response.status_code == 200 and result.get('success'):
                        return redirect('home')
                    error_message = 'Message send nahi ho paya. Thodi der baad try karein.'
                except requests.RequestException:
                    error_message = 'Network issue ki wajah se message nahi bheja ja saka.'
    else:
        form = ContactFrom()

    return render(
        request,
        'home/contact.html',
        {'form': form, 'error_message': error_message},
    )