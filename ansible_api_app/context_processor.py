from .models import Service, SubService
from django.db.models import Prefetch
from django.core.cache import cache
from datetime import datetime

def get_extra_context(request):
    services = Service.objects.all()
    sub_services = SubService.objects.all()
    context = {
        'services': services,
        'sub_services': sub_services
    }
    return context