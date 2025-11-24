from django.shortcuts import render
import requests
from .models import Playbook
from django.shortcuts import render, redirect

def index(request):
    return render(request, 'index.html')

class ManagePlaybooks:
    playbooks_update_api = "http://10.10.200.147:5000/playbooks"
    @staticmethod
    def sync_playbooks(request):
        response = requests.get(ManagePlaybooks.playbooks_update_api)
        response.raise_for_status()
        pb_list = response.json()

        for pb_name in pb_list:
            Playbook.objects.update_or_create(name=pb_name)

        return redirect("playbook_list")

    @staticmethod
    def playbooks_list(request):
        playbooks = Playbook.objects.all().order_by("name")
        return render(request, "playbooks_list.html", {"playbooks": playbooks})
