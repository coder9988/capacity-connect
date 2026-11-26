from django.contrib import admin

from .models import AnswerOption, Question, Quiz, QuizAttempt

admin.site.register(Quiz)
admin.site.register(Question)
admin.site.register(AnswerOption)
admin.site.register(QuizAttempt)
