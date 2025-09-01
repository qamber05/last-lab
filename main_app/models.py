from django.db import models

# Create your models here.
class City(models.Model):
    name= models.CharField(max_length=80)
    is_expensive = models.BooleanField(default=False)

    class Meta:
        db_table = "City"
        
    def __str__(self):
        return self.name
        
class Experience(models.Model):
    category_choices={  #django documentation
        'restaurant':'Restaurant',
        'hotel':'Hotel',
        'transports':'Transport',
        'activity':'Activity'
    }
    city=models.ForeignKey(City, related_name='cities', on_delete=models.CASCADE)
    category=models.CharField(max_length=10,choices=category_choices,default='experience')
    cost=models.IntegerField()
    details=models.CharField(max_length=150)
    
    class Meta:
        db_table='experience'
    
    def __str__(self):
        return self.city