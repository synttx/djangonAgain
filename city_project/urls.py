
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('city_app.urls')),
]

handler404 = 'city_app.views.custom_404_view'
