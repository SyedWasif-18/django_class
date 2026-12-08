from django.db import models

# Create your models here.
class Department(models.Model):
    name=models.CharField(max_length=30)
    location=models.CharField(max_length=30)

    def __str__(self):
        return f"{self.name}-{self.location}"

class Employee(models.Model):
    first_name=models.CharField(max_length=30)
    last_name=models.CharField(max_length=30)
    email=models.EmailField(max_length=30)
    role=models.CharField(max_length=30,null=True)
    image=models.ImageField(upload_to='emp_images/',default='emp.png')
    age=models.IntegerField()
    active=models.BooleanField(default=True)
    salary=models.DecimalField(max_digits=10,decimal_places=2,blank=True,null=True)
    department=models.ForeignKey(Department,on_delete=models.SET_NULL,null=True)
    manager=models.ForeignKey('self',on_delete=models.SET_NULL,null=True,blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def full_name(self):
        return f"{self.first_name} {self.last_name}"
    