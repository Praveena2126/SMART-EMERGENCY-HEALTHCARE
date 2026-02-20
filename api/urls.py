from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),            # login page
    path('donar/', views.donar, name='donar'),          # donor page
    path('recipitant/', views.recipitant, name='recipitant'),  # receiver page
    path('bloodcamp/', views.bloodcamp, name='bloodcamp'),     # blood camp page
    path('medicine/', views.medicine, name='medicine'),         # medicine page
    path('emergency/', views.emergency, name='emergency'),     # emergency page
    path('physiotheraphy/', views.physiotheraphy, name='physiotheraphy'),  # physiotherapy page
    path('bloodbank/', views.bloodbank, name='bloodbank'),     # blood bank page
    path('homenurse/', views.homenurse, name='homenurse'),     # home nurse page
]
