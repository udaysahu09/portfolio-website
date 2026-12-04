from django.contrib import admin

# Register your models here.
from .models import Project, Skill, Education ,Contact

admin.site.register(Contact)

admin.site.register(Project)

admin.site.register(Skill)
admin.site.register(Education)