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

        candidate = Candidate.objects.create(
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

        job = Job.objects.first()

        if job:

            candidate.score = calculate_score(
                skills,
                job.required_skills
            )

        candidate.save()

        return redirect("upload_resume")

    return render(request, "upload.html")


def dashboard(request):

    candidates = Candidate.objects.all().order_by("-score")

    return render(
        request,
        "dashboard.html",
        {
            "candidates": candidates
        }
    )