from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Hotel_Model

# class Serializerview(serializers.ModelSerializer):
#     password=serializers.CharField(write_only=True)
#     class Meta:
#         model = User
#         fields =  '__all__'    #['id , username , password'] 
  
#     def create(self,validated_data):
#         user =User.objects.create_user(
#             username=validated_data['email'],
#             email=validated_data['email'],
#             password=validated_data['password'],
#         )     
#         return user

        
class HotelSerializer(serializers.ModelSerializer):
        class Meta:
            model = Hotel_Model
            fields =  '__all__' # ["Hotel_Name" , "Address" , "City" , "state"]       