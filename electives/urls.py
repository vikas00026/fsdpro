from django.urls import path
from . import views

urlpatterns = [
    path('', views.course_list, name='home'),
    path('course/<int:course_id>/', views.course_detail),
    path('test/<int:course_id>/', views.take_test),
]