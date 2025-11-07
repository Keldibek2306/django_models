from django.db import models

class Task(models.Model):
    name = models.CharField(max_length=128)
    description = models.TextField()


    def __repr__(self):
        return f'Task(id={self.id}, name="{self.name}")'

    def __str__(self):
        return f'Task(id={self.id}, name="{self.name}")'