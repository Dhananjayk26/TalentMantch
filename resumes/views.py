from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from accounts.permissions import IsHR

from resumes.models import Resume, JobDescription
from resumes.serializers import ResumeUploadSerializer, JobDescriptionCreateSerializer
from resumes.utils import extract_text_from_pdf

from resumes.services.profile_extractor import extract_profile
from resumes.services.skill_extractor import extract_skills
from resumes.services.experience_extractor import extract_experience_years
from resumes.services.role_normalizer import normalize_role
from resumes.services.ranking_engine import rank_resumes_for_jd, filter_by_fit

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from accounts.permissions import IsHR
from resumes.models import JobDescription
from resumes.serializers import JobDescriptionListSerializer

# =========================================================
# Resume Upload API
# =========================================================
class ResumeUploadAPIView(APIView):
    permission_classes = [IsAuthenticated, IsHR]

    def post(self, request):
        serializer = ResumeUploadSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=400)

        resume = serializer.save()

        # -------------------------
        # PHASE 1: PDF Text Extraction
        # -------------------------
        text, status_flag, confidence, error = extract_text_from_pdf(
            resume.file.path
        )

        resume.raw_text = text
        resume.extraction_status = status_flag
        resume.confidence_score = confidence
        resume.error_message = error

        if status_flag != "success":
            resume.save()
            return Response(
                {"error": "Resume text extraction failed"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # -------------------------
        # PHASE 2.5: PROFILE EXTRACTION (SINGLE SOURCE OF TRUTH)
        # -------------------------
        profile = extract_profile(text)

        resume.name = profile["name"]
        resume.email = profile["email"]
        resume.phone = profile["phone"]

        resume.experience_text = profile["sections"]["experience"]
        resume.education_text = profile["sections"]["education"]

        # -------------------------
        # PHASE 2.3: SKILLS
        # -------------------------
        resume.skills = extract_skills(
            profile["sections"]["skills"]
        )

        # -------------------------
        # PHASE 2.3: EXPERIENCE YEARS
        # -------------------------
        resume.total_experience_years = extract_experience_years(
            resume.experience_text
        )

        # -------------------------
        # PHASE 2.3: ROLE NORMALIZATION
        # -------------------------
        resume.normalized_role = normalize_role(
            profile["sections"]["summary"] + " " + resume.experience_text
        )

        resume.save()

        return Response(
            {
                "resume_id": resume.id,
                "name": resume.name,
                "email": resume.email,
                "phone": resume.phone,
                "skills": resume.skills,
                "experience_years": resume.total_experience_years,
                "role": resume.normalized_role,
            },
            status=status.HTTP_201_CREATED
        )


# =========================================================
# JD Create API
# =========================================================
class JobDescriptionCreateAPIView(APIView):
    permission_classes = [IsAuthenticated, IsHR]

    def post(self, request):
        serializer = JobDescriptionCreateSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=400)

        jd = serializer.save()

        return Response(
            {
                "jd_id": jd.id,
                "title": jd.title,
                "message": "Job Description created successfully"
            },
            status=status.HTTP_201_CREATED
        )


# =========================================================
# JD Match Results API
# =========================================================
class JDMatchResultsAPIView(APIView):
    permission_classes = [IsAuthenticated, IsHR]

    def get(self, request, jd_id):
        try:
            jd = JobDescription.objects.get(id=jd_id)
        except JobDescription.DoesNotExist:
            return Response({"error": "JD not found"}, status=404)

        resumes = Resume.objects.all()
        ranked = rank_resumes_for_jd(resumes, jd)

        fit = request.query_params.get("fit")
        if fit:
            ranked = filter_by_fit(ranked, fit)

        return Response(
            {
                "jd_id": jd.id,
                "jd_title": jd.title,
                "total_candidates": len(ranked),
                "results": ranked,
            }
        )

# =========================================================
# List All JD
# =========================================================

class JobDescriptionListAPIView(APIView):
    permission_classes = [IsAuthenticated, IsHR]

    def get(self, request):
        jds = JobDescription.objects.all().order_by("-id")  # DESC
        serializer = JobDescriptionListSerializer(jds, many=True)
        return Response(serializer.data)