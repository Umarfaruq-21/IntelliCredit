from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.core.files.storage import default_storage
from core.services.extractor import extract_text
from django.conf import settings
import os
from core.ai.risk_engine import calculate_risk
from core.services.research import get_news, analyze_sentiment
from core.services.report import generate_report
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes
from .models import Analysis

# Create your views here.
@api_view(['GET'])
def test_api(request):
    return Response({"message": "Django backend working ✅"})

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def upload_file(request):
    if not request.user.is_staff:
        return Response({"error": "Unauthorized"}, status=403)
    file = request.FILES.get('file')
    notes = request.data.get('notes', '')
    company = request.data.get('company', 'company')

    if not file:
        return Response({"error": "No file uploaded"}, status=400)

    file_path = default_storage.save(f"uploads/{file.name}", file)
    full_path = os.path.join(settings.MEDIA_ROOT, file_path)

    text = extract_text(full_path)

    # 🧠 AI logic
    headlines = get_news(company)
    sentiment = analyze_sentiment(headlines)

    result = calculate_risk(text, notes)
    report_path = generate_report(result, headlines)
    # adjust risk based on sentiment
    if sentiment < 0:
        result["score"] += 20
        result["reasons"].append("Negative news sentiment")
    
    Analysis.objects.create(
        user=request.user,
        company=company,
        notes=notes,
        decision=result["decision"],
        score=result["score"],
        loan_limit=result["loan_limit"],
        interest_rate=result.get("interest_rate", 0)
    )
    return Response({
        "message": "Full analysis complete ✅",
        "result": result,
        "news": headlines,
        "report": report_path
    })


@api_view(['POST'])
def register(request):
    username = request.data.get("username")
    password = request.data.get("password")

    if User.objects.filter(username=username).exists():
        return Response({"error": "User already exists"}, status=status.HTTP_400_BAD_REQUEST)

    user = User.objects.create_user(username=username, password=password)
    return Response({"message": "User created successfully"})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_history(request):
    analyses = Analysis.objects.filter(user=request.user).order_by('-created_at')

    data = []
    for a in analyses:
        data.append({
            "company": a.company,
            "decision": a.decision,
            "score": a.score,
            "loan_limit": a.loan_limit,
            "date": a.created_at.strftime("%Y-%m-%d %H:%M")
        })

    return Response(data)