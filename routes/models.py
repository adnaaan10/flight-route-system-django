from django.db import models

class Airport(models.Model):
    name = models.CharField(max_length=20)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True)
    distance = models.IntegerField()

    def __str__(self):
        return self.name
    
