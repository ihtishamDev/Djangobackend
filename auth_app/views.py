from django.shortcuts import render
# from .serializers import Serializerview
from .serializers import serializers
# from .serializers import User
from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Hotel_Model
from .serializers import HotelSerializer
# from django.contrib.auth.models import User

# class LoginAPI(APIView):
#     def post(self , request):
 
#             serializer = Serializerview(data=request.data)
#             if serializer.is_valid():

#                 serializer.save()
#                 return Response({'message ' : 'user regiester successfully '} , status=status.HTTP_201_CREATED)
#             return Response(serializer.errors , status=status.HTTP_201_CREATED)
    




# Create your views here.

class CreateAPIView(generics.ListCreateAPIView):
    queryset = Hotel_Model.objects.all()
    serializer_class = HotelSerializer

class DeleteUpdateAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Hotel_Model.objects.all()
    serializer_class = HotelSerializer




    
    














# class LoginAPI(APIView):
#     def post(self , request):
#         try:
#             data = request.data
#             serializer = Serializerview(data=data)
#             if serializer.is_valid():
#                 email = serializer.data['email']
#                 password = serializer.data['password']

#         user = authenticate(email=email , password = password)

#         if user is None:
#             return Response ({
#                 'status' : 400,
#                 'message' : 'invalid password',
#                 'data' : {}  })
            
#         refresh = RefreshToken.foruser(user)
#         return jResponse ({
#             'refresh': str(refresh),
#             'access': str(refresh.access_token),

#         })
    
#         return
