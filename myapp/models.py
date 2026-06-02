from django.db import models


class Job(models.Model):
    title = models.CharField(max_length=200)
    required_skills = models.TextField()
    description = models.TextField()

    def __str__(self):
        return self.title


class Candidate(models.Model):
    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    name = models.CharField(max_length=100)
    email = models.EmailField()
    resume = models.FileField(upload_to='resumes/')

    extracted_skills = models.TextField(blank=True)
    summary = models.TextField(blank=True)
    score = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name