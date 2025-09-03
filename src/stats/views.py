from django.shortcuts import render, get_object_or_404
from quiz.models import Exam
from .models import ExamAttempt
from django.db.models import Avg, Count

def exam_stats(request, exam_id):
    """Vista con estadísticas de un examen"""
    exam = get_object_or_404(Exam, id=exam_id)
    attempts = ExamAttempt.objects.filter(exam=exam)

    stats = attempts.aggregate(
        avg_score=Avg('score'),
        total_attempts=Count('id')
    )

    context = {
        'exam': exam,
        'stats': stats,
        'attempts': attempts
    }
    return render(request, 'stats/exam_stats.html', context)
