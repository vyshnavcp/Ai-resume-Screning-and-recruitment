from django.contrib import admin
from .models import Candidate, Job
# Register your models here.


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'required_skills')


@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'email',
        'score',
        'created_at'
    )