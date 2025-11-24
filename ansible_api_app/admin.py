from django.contrib import admin
from .models import Service, SubService, Playbook

# Register your models here.
admin.site.register(Service)
admin.site.register(SubService)
admin.site.register(Playbook)