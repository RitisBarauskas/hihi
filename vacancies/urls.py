from django.urls import path

from vacancies.views import job_detail, company_detail, IndexView

app_name = 'vacancies'

urlpatterns = [
    path('job/<int:job_id>/', job_detail, name='job_detail'),
    path('company/<int:company_id>/', company_detail, name='company_detail'),
    path('', IndexView.as_view(), name='index'),
]
