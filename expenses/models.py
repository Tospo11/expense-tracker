from django.db import models
from django.contrib.auth.models import User

class Expense(models.Model):
   CATEGORY_CHOICES = [
      ('Food', 'Food'),
      ('Transportation', 'Transportation'),
      ('Rent', 'Rent'),
      ('Bills', 'Bills'),
      ('Provision', 'Provision'),
   ]

   user = models.ForeignKey(User, on_delete=models.CASCADE)
   amount = models.DecimalField(max_digits=10, decimal_places=2)
   description = models.CharField(max_length=255)
   date = models.DateField()
   category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)

   created_at = models.DateTimeField(auto_now_add=True)
   
   def __str__(self):
       return f"{self.user.username} - {self.amount} on {self.date}"