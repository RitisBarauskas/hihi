from django.urls import path

from vacancies.views import index, job_detail, company_detail

app_name = 'vacancies'

urlpatterns = [
    path('job/<int:job_id>/', job_detail, name='job_detail'),
    path('company/<int:company_id>/', company_detail, name='company_detail'),
    path('', index, name='index'),
]
