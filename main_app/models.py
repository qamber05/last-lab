from django.db import models

# Create your models here.
class Car(models.Model):
    name= models.CharField(max_length=80)

    class Meta:
        db_table = "Car"
        
    def __str__(self):
        return self.name
class detail(models.Model):
    car= models.ForeignKey(Car, related_name='car', on_delete=models.CASCADE)
    year= models.CharField(max_length=100)
    model= models.CharField(max_length=100)
    color= models.CharField(max_length=100)
    tinted= models.BooleanField(default=False)

    class Meta:
        db_table = "detail"
        
    def __str__(self):
        return self.car