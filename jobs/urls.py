from django.urls import path
from .views import job_list, job_detail, apply_job

urlpatterns = [
    path('<str:category>/', job_list, name='job_list'),
    path('detail/<int:id>/', job_detail, name='job_detail'),
    path('apply/<int:id>/', apply_job, name='apply_job'),
]





