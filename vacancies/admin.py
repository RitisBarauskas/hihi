from django.contrib import admin
from django.utils.html import format_html

from vacancies.models import Skill, Company, Category, Job, Application, CVModel


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'color', 'color_display')
    search_fields = ('name', 'slug')
    ordering = ('name',)

    @admin.display(description='Превью')
    def color_display(self, obj):
        return format_html(
            '<div style="width: 50px; height: 20px; background-color: {};"></div>',
            obj.color
        )



@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'email', 'phone', 'tax_id', 'employee_count')
    search_fields = ('name', 'city', 'email', 'phone', 'tax_id')
    ordering = ('name',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'company__name', 'salary', 'is_remote', 'is_full_time', 'is_active', 'count_applications')
    list_filter = ('is_remote', 'is_full_time', 'is_active', 'categories')
    search_fields = ('title', 'description', 'company__name')
    ordering = ('title',)
    filter_horizontal = ('categories', 'skills')

    @admin.display(description='Отклики')
    def count_applications(self, obj):
        return obj.applications.count()


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('job', 'cv__user__email', 'status', 'applied_at')
    list_filter = ('status', 'applied_at')
    ordering = ('-applied_at',)


@admin.register(CVModel)
class CVModelAdmin(admin.ModelAdmin):
    pass
