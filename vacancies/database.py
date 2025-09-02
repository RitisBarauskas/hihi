COMPANIES = [
    {
        'id': 1,
        'name': 'TechCorp',
        'tax_id': '123456789',
        'city': 'New York',
        'address': '123 Tech Street',
        'description': 'A leading technology company specializing in innovative solutions.',
        'employee_count': 500,
        'website': 'https://www.techcorp.com',
        'email': 'info@techcorp.com',
        'phone': '+1-555-1234',
    },
    {
        'id': 2,
        'name': 'HealthPlus',
        'tax_id': '987654321',
        'city': 'San Francisco',
        'address': '456 Health Avenue',
        'description': 'A healthcare company focused on improving patient outcomes through technology.',
        'employee_count': 300,
        'website': 'https://www.healthplus.com',
        'email': 'info@healthplus.com',
        'phone': '+1-555-5678',
    },
]

CATEGORIES = [
    {
        'id': 1,
        'name': 'Software Development',
        'description': 'Jobs related to software development and programming.',
    },
    {
        'id': 2,
        'name': 'Healthcare',
        'description': 'Jobs in the healthcare industry, including medical and support roles.',
    },
]

JOBS = [
    {
        'id': 1,
        'title': 'Software Engineer',
        'description': 'Develop and maintain web applications.',
        'salary': 90000,
        'company_id': 1,
        'is_remote': True,
        'is_full_time': True,
        'category_ids': [1],
        'skills': ['Python', 'Django', 'JavaScript'],
        'is_active': True,
    },
    {
        'id': 2,
        'title': 'Nurse Practitioner',
        'description': 'Provide patient care and support in a clinical setting.',
        'salary': 80000,
        'company_id': 2,
        'is_remote': False,
        'is_full_time': True,
        'category_ids': [2],
        'skills': ['Patient Care', 'Medical Knowledge', 'Communication'],
        'is_active': True,
    },
]


def get_jobs():
    return JOBS


def get_companies():
    return COMPANIES


def get_categories():
    return CATEGORIES
