from django.contrib import admin
from .models import Hotel_Model  # Correctly import the model


# class HotelAdmin(admin.ModelAdmin):
#     list_display = ('Hotel_Name', 'City', 'State', 'Zip_code', 'Phone_Number')
#     search_fields = ('Hotel_Name', 'City')
#     list_filter = ('State',)
admin.site.register(Hotel_Model)
