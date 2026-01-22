from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('courses/', views.courses, name='courses'),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('course/<int:id>/', views.course_detail, name='course_detail'),
    path('contact/', views.contact, name='contact'),
    path('login/', views.login_page, name='login'),
    path('logout/', views.logout_page, name='logout'),
    path('enroll/<int:id>/', views.enroll_course, name='enroll'),
    path('my-courses/', views.my_courses, name='my_courses'),
    path('register/', views.register, name='register'),
    
]
