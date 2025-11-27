from django.shortcuts import render
import requests
from .models import Playbook
from django.shortcuts import render, redirect
from django.http import HttpResponse

def index(request):
    return render(request, 'index.html')

class ManagePlaybooks:
    playbooks_update_api = "http://10.10.200.147:5000/playbooks"
    playbook_run_api = "http://10.10.200.147:5000/"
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
        url = ManagePlaybooks.playbook_run_api + pb_name
        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            response_json = response.json()
            data = {
                "status": response_json.status,
                "pb_name": response_json.rc,
                "result": response_json.result
                }
        except Exception as e:
            return HttpResponse(f"Ошибка запуска плейбука: {e}", status=500)
        return render(request, "playbook_run_result.html", data)