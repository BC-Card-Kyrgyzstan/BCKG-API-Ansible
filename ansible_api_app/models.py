from django.db import models

class Service(models.Model):
    service_id = models.AutoField(unique=True, primary_key=True)
    name = models.CharField(max_length=120, verbose_name="Наименование (отображаемое)")
    show = models.BooleanField(default=True, verbose_name="Отображение в главном меню")

    def __str__(self):
        return self.name
    
class SubService(models.Model):
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    name = models.CharField(max_length=120, verbose_name="Наименование (отображаемое)")
    url = models.CharField(max_length=120, blank=True, null=True)
    show = models.BooleanField(default=True, verbose_name="Отображение в главном меню")
    
    def __str__(self):
        return self.name
    
class Playbook(models.Model):
    name = models.CharField(max_length=255)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name