from django.urls import path
from .views import home, register, user_login, user_logout, dashboard, job_alerts, resume_builder

urlpatterns = [
    path('', home, name='home'),
    path('register/', register, name='register'),
    path('login/', user_login, name='login'),
    path('logout/', user_logout, name='logout'),
    path('dashboard/', dashboard, name='dashboard'),
    path('job-alerts/', job_alerts, name='job_alerts'),
    path('resume-builder/', resume_builder, name='resume_builder'),
]








