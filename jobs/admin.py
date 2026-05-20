from django.contrib import admin
from django.http import HttpResponse
import csv

from .models import Category, job, Application

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'Category', 'created_by')
    list_filter = ('Category', 'company')
    search_fields = ('title', 'company', 'description')

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'job', 'created_at')
    search_fields = ('name', 'email', 'phone', 'skills', 'experience', 'job__title')
    list_filter = ('job__Category',)
    actions = ['export_as_csv']

    def export_as_csv(self, request, queryset):
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="applications.csv"'
        writer = csv.writer(response)
        writer.writerow(['Job', 'Name', 'Email', 'Phone', 'Skills', 'Experience', 'Resume', 'Applied At'])
        for app in queryset:
            writer.writerow([app.job.title, app.name, app.email, app.phone, app.skills, app.experience, app.resume.url if app.resume else '', app.created_at])
        return response
    export_as_csv.short_description = 'Export selected applications to CSV'


# adnmin - sakshi
# password - saksham