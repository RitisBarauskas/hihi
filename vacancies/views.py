from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView

from vacancies.models import Job, Company


class IndexView(ListView):
    model = Job
    template_name = 'vacancies/index.html'
    context_object_name = 'jobs'

    def get_queryset(self):
        return Job.objects.prefetch_related('skills', 'company__jobs').all()


def job_detail(request, job_id: int):
    job = get_object_or_404(Job, id=job_id)

    return render(request, 'vacancies/job_detail.html', context={'job': job})


def company_detail(request, company_id: int):
    company = get_object_or_404(Company, id=company_id)
    jobs = company.jobs.all()

    return render(
        request,
        'vacancies/company_detail.html',
        context={'company': company, 'jobs': jobs},
    )
