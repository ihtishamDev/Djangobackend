from django.db import models

class Hotel_Model(models.Model):  # Correct naming convention
    Hotel_Name = models.CharField(max_length=100)
    Address = models.CharField(max_length=100) 
    City = models.CharField(max_length=100) 
    State = models.CharField(max_length=100) 
    Zip_code = models.IntegerField() 
    photo = models.ImageField(upload_to='hotel_photos/', null=True, blank=True)
    Name = models.CharField(max_length=100) 
    Phone_Number = models.CharField(max_length=100)
    # image = models.ImageField(upload_to='hotel_images/', null=True, blank=True)



    def __str__(self):
        return self.Hotel_Name












# from rest_frameworks import models
# Create your models here.

# class model_auth(models.Model):
#     email = models.CharField(max_length=100)
#     password = models.CharField(max_length=100)
#     confirm_password = models.CharField(max_length=100)
