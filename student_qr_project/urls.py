from django.contrib import admin
from django.urls import path
from schoolapp import views

urlpatterns = [
    path('', views.index, name='student_list'),
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('generate-qr/<int:student_id>/', views.generate_qr, name='generate_qr'),
    path('student/<int:student_id>/qr/', views.generate_qr, name='generate_qr'),
    path('student/<int:student_id>/profile/', views.student_profile, name='student_profile'),
    
]