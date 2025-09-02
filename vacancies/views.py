from django.http import Http404
from django.shortcuts import render

from vacancies import database


def index(request):
    jobs = database.get_jobs()
    return render(request, 'vacancies/index.html', context={'jobs': jobs})


def job_detail(request, job_id: int):
    jobs = database.get_jobs()
    job = next((job for job in jobs if job['id'] == job_id), None)
    if not job:
        raise Http404('Job not found')

    return render(request, 'vacancies/job_detail.html', context={'job': job})


def company_detail(request, company_id: int):
    companies = database.get_companies()
    company = next((company for company in companies if company['id'] == company_id), None)
    if not company:
        raise Http404('Company not found')

    jobs = database.get_jobs()
    company_jobs = [job for job in jobs if job['company_id'] == company_id]

    return render(
        request,
        'vacancies/company_detail.html',
        context={'company': company, 'jobs': company_jobs},
    )
