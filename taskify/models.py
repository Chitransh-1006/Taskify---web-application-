from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
# Create your models here.
class Task(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='user')
    title = models.TextField(blank=False,max_length=100)
    description = models.TextField(max_length=200,blank=True)
    completed = models.BooleanField(default=False)
    time = models.DateTimeField(auto_now_add=True)
    due_date = models.DateField(default=timezone.now,blank=True)
    priority_choices = [
        ('low','Low'),
        ('medium','Medium'),
        ('high','High'),
    ]
    priority = models.CharField(choices=priority_choices,max_length=10,default='low')
    category_choices = [
        ('work', 'Work'),
        ('study', 'Study'),
        ('personal', 'Personal'),
    ]
    category = models.CharField(choices=category_choices,max_length=10,default='personal')
    def __str__(self):
        return f"{self.title}\n{self.description}\n({'Done' if self.completed else 'Pending'})"