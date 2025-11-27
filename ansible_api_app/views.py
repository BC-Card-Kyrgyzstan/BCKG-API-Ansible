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
        print("syncronizing is started")
        response = requests.get(ManagePlaybooks.playbooks_update_api)
        response.raise_for_status()
        pb_list = response.json()

        for pb_name in pb_list:
            Playbook.objects.update_or_create(name=pb_name)
        print("syncronizing is completed")
        return redirect("playbooks_list")

    @staticmethod
    def playbooks_list(request):
        print("getting playbooks from DB is started")
        playbooks = Playbook.objects.all().order_by("name")
        print("getting playbooks from DB is completed")
        return render(request, "playbooks_list.html", {"playbooks": playbooks})
    
    @staticmethod
    def playbook_run(request, pb_name):
        data = {
            "status": "OK",
            "pb_name": pb_name
        }
        return render(request, "playbook_run_result.html", data)