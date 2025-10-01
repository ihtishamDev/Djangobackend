from django.contrib import admin
from django.urls import path, include
# from django.contrib import settings
# from django.conf.urls.static import static
# from auth_app import urls as auth_urls  # Import with an alias to avoid confusion

urlpatterns = [
    path('admin/', admin.site.urls),
    # path('', include(auth_urls))  # Use the imported alias
    path('',include('auth_app.urls'))

] 
# + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

