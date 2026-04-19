from rest_framework import serializers
from .models import AnswerModel, ResultModel

class AnswerSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')
    quiz = serializers.ReadOnlyField(source='quiz.title')
    question = serializers.ReadOnlyField(source='question.question')
    selected_choice = serializers.ReadOnlyField(source='choice.choice_text')

    class Meta:
        model = AnswerModel
        fields = ('id', 'user', 'quiz', 'question', 'selected_choice', 'is_correct', 'created_at')

class ResultSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')
    quiz = serializers.ReadOnlyField(source='quiz.title')

    class Meta:
        model = ResultModel
        fields = ('id', 'user', 'quiz', 'total_answers', 'completed_answers', 'correct_answers', 'wrong_answers',
                  'percentage', 'is_complete'
                )
    