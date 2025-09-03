from django.db import models
from django.contrib.auth.models import User
from quiz.models import Exam, Question, Choice

class ExamAttempt(models.Model):
    """Registro de intentos de examen"""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    score = models.FloatField(default=0)  # porcentaje de aciertos
    time_spent = models.DurationField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.exam.title} ({self.score}%)"

class QuestionAttempt(models.Model):
    """Registro de respuestas por pregunta"""
    attempt = models.ForeignKey(ExamAttempt, on_delete=models.CASCADE, related_name="questions_attempted")
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    chosen_option = models.ForeignKey(Choice, on_delete=models.SET_NULL, null=True, blank=True)
    is_correct = models.BooleanField(default=False)
