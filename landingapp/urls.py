from django.contrib import admin
from django.urls import path
from landingapp import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('starterpage/', views.starterpage, name='starterpage'),
    path('services/', views.services, name='services'),
    path('pricing/', views.pricing, name='pricing'),
    path('servicedetails/', views.servicedetails, name='servicedetails'),
     path('contact/',views.contact, name='contact'),

    path('features', views.features, name='features'),
    path('schedule',views.schedule, name='schedule'),
]