from django.shortcuts import render
from datetime import datetime
from django.shortcuts import redirect, render
from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse
from myapp.models import * 
from django.contrib.auth.models import User,Group
from django.contrib.auth import authenticate,login
from myapp.models import *
import pdfplumber
from .forms import ResumeForm
from .utils import (
    extract_resume_text,
    calculate_score
)

from .ai import (
    extract_skills,
    generate_summary
)
# Create your views here.



def upload_resume(request):

    if request.method == "POST":

        job_id = request.POST.get("job")
        selected_job = Job.objects.get(id=job_id)

        candidate = Candidate.objects.create(
            job=selected_job,  # remove this line if Candidate model has no job field
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            resume=request.FILES.get("resume")
        )

        resume_text = extract_resume_text(
            candidate.resume.path
        )

        skills = extract_skills(resume_text)

        summary = generate_summary(resume_text)

        candidate.extracted_skills = skills
        candidate.summary = summary

        candidate.score = calculate_score(
            skills,
            selected_job.required_skills
        )

        candidate.save()

        return redirect("upload_resume")

    jobs = Job.objects.all()

    return render(
        request,
        "upload.html",
        {
            "jobs": jobs
        }
    )



def dashboard(request):

    jobs = Job.objects.all()

    job_id = request.GET.get("job")

    candidates = Candidate.objects.all()

    if job_id:
        candidates = candidates.filter(job_id=job_id)

    candidates = candidates.order_by("-score")

    return render(
        request,
        "dashboard.html",
        {
            "candidates": candidates,
            "jobs": jobs,
            "selected_job": job_id
        }
    )
