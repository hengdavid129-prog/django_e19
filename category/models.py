from django.db import models

# Create your models here.
class Category(models.Model):
    #Behind the scence django will create primary key column id:BigInt
    name = models.CharField(max_length=50)

    # def __str__(self):
    #     """This makes the object print nicely in the admin panel and console."""
    #     return self.name
    
