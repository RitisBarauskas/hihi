from django.contrib.auth import get_user_model
from django.db.models import (
    Model,
    CharField,
    TextField,
    PositiveIntegerField,
    EmailField,
    ForeignKey,
    BooleanField,
    ManyToManyField,
    CASCADE, DateTimeField, DateField,
)

from vacancies.enums import ApplicationStatusEnum

User = get_user_model()


class Skill(Model):
    name = CharField(max_length=100, verbose_name='Название навыка')
    slug = CharField(max_length=100, unique=True, verbose_name='Слаг навыка')
    color = CharField(max_length=7, verbose_name='Цвет в HEX', blank=True, null=True)

    class Meta:
        verbose_name = 'Навык'
        verbose_name_plural = 'Навыки'
        ordering = ['name']

    def __str__(self):
        return self.name


class Company(Model):
    name = CharField(max_length=255, verbose_name='Название компании')
    description = TextField(verbose_name='Описание компании')
    city = CharField(max_length=100, verbose_name='Город')
    address = CharField(max_length=255, verbose_name='Адрес')
    website = CharField(max_length=255, blank=True, null=True, verbose_name='Веб-сайт')
    email = EmailField(max_length=100, verbose_name='Email')
    phone = CharField(max_length=20, verbose_name='Телефон', unique=True)
    tax_id = CharField(max_length=50, unique=True, verbose_name='ИНН')
    employee_count = PositiveIntegerField(verbose_name='Количество сотрудников')

    class Meta:
        verbose_name = 'Компания'
        verbose_name_plural = 'Компании'
        ordering = ['name']

    def __str__(self):
        return f'{self.name} ({self.tax_id})'


class Category(Model):
    name = CharField(max_length=100, verbose_name='Название категории')
    description = TextField(verbose_name='Описание категории', blank=True, null=True)

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['name']

    def __str__(self):
        return self.name


class Job(Model):
    title = CharField(max_length=255, verbose_name='Название вакансии')
    description = TextField(verbose_name='Описание вакансии')
    salary = PositiveIntegerField(verbose_name='Зарплата')
    company = ForeignKey(Company, on_delete=CASCADE, related_name='jobs', verbose_name='Компания')
    is_remote = BooleanField(default=False, verbose_name='Удаленная работа')
    is_full_time = BooleanField(default=True, verbose_name='Полная занятость')
    categories = ManyToManyField(Category, related_name='jobs', verbose_name='Категории')
    skills = ManyToManyField(Skill, related_name='jobs', verbose_name='Навыки')
    is_active = BooleanField(default=True, verbose_name='Активна')

    class Meta:
        verbose_name = 'Вакансия'
        verbose_name_plural = 'Вакансии'
        ordering = ['-id']

    def __str__(self):
        return self.title


class CVModel(Model):
    user = ForeignKey(User, on_delete=CASCADE, related_name='cvs', verbose_name='Пользователь')
    title = CharField(max_length=255, verbose_name='Заголовок CV')
    content = TextField(verbose_name='Содержание CV')
    created_at = DateField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = DateTimeField(auto_now=True, verbose_name='Дата обновления')
    is_active = BooleanField(default=True, verbose_name='Активно')
    skills = ManyToManyField(Skill, related_name='cvs', verbose_name='Навыки', blank=True)
    desired_salary = PositiveIntegerField(verbose_name='Желаемая зарплата', blank=True, null=True)
    categories = ManyToManyField(Category, related_name='cvs', verbose_name='Категории')
    experience_years = PositiveIntegerField(verbose_name='Опыт работы (лет)', blank=True, null=True)
    education = TextField(verbose_name='Образование', blank=True, null=True)
    phone = CharField(max_length=20, verbose_name='Телефон', blank=True, null=True)
    email = EmailField(max_length=100, verbose_name='Email', blank=True, null=True)
    city = CharField(max_length=100, verbose_name='Город', blank=True, null=True)

    class Meta:
        verbose_name = 'Резюме'
        verbose_name_plural = 'Резюме'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.title} - {self.user.username}'


class Application(Model):
    job = ForeignKey(Job, on_delete=CASCADE, related_name='applications', verbose_name='Вакансия')
    cv = ForeignKey(CVModel, on_delete=CASCADE, related_name='applications', verbose_name='Резюме')
    cover_letter = TextField(verbose_name='Сопроводительное письмо', blank=True, null=True)
    applied_at = DateTimeField(auto_now_add=True, verbose_name='Дата подачи заявки')
    status = CharField(
        max_length=50,
        default=ApplicationStatusEnum.PENDING.value,
        verbose_name='Статус заявки',
        choices=[(status.value, status.name) for status in ApplicationStatusEnum],
    )

    class Meta:
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'
        ordering = ['-applied_at']

    def __str__(self):
        return f'Заявка на {self.job.title} от {self.cv.user.username}'
