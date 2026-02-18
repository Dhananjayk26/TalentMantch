from django.db import models

class Resume(models.Model):
    file = models.FileField(upload_to="resumes/")
    raw_text = models.TextField(blank=True)

    extraction_status = models.CharField(
        max_length=20,
        choices=[
            ("success", "Success"),
            ("partial", "Partial"),
            ("failed", "Failed")
        ],
        default="failed"
    )

    extraction_method = models.CharField(
        max_length=50,
        default="pdfplumber"
    )

    confidence_score = models.FloatField(default=0.0)
    error_message = models.TextField(blank=True)

    name = models.CharField(max_length=255, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=50, blank=True)

    skills = models.JSONField(default=list, blank=True)
    experience_text = models.TextField(blank=True)
    education_text = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    # Phase 2.3 additions
    total_experience_years = models.FloatField(null=True, blank=True)
    normalized_role = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"Resume {self.pk}"

class JobDescription(models.Model):
    title = models.CharField(max_length=255)
    raw_text = models.TextField()

    # Parsed fields (Phase 3+)
    normalized_role = models.CharField(max_length=100, blank=True)

    seniority = models.CharField(
        max_length=50,
        choices=[
            ("junior", "Junior"),
            ("mid", "Mid"),
            ("senior", "Senior"),
            ("lead", "Lead"),
            ("unknown", "Unknown"),
        ],
        default="unknown"
    )

    required_skills = models.JSONField(default=list, blank=True)
    nice_to_have_skills = models.JSONField(default=list, blank=True)
    min_experience_years = models.FloatField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title