from django.shortcuts import render, get_object_or_404
from rest_framework.decorators import api_view, permission_classes
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import AnswerModel, ResultModel
from quizes.models import QuestionModel, ChoiceModel, QuizModel
from .serializers import AnswerSerializer, ResultSerializer
from rest_framework.permissions import IsAuthenticated
from django.db.models import Count, Q

# Create your views here.
class AnswerAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, quiz_id, question_id, choice_id):
        quiz = get_object_or_404(QuizModel, id=quiz_id)
        question = get_object_or_404(QuestionModel, id=question_id, quiz=quiz)
        choice = get_object_or_404(ChoiceModel, id=choice_id, question=question)

        answer_serializer = AnswerSerializer(data = {})
        if not answer_serializer.is_valid():
            return Response(answer_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        answer_serializer.save(
            user = request.user,
            quiz = quiz,
            question=question, 
            selected_choice=choice,
            is_correct = choice.is_correct
            )
        
        user_answers = AnswerModel.objects.filter(user=request.user, quiz=quiz)
        total_questions = QuestionModel.objects.filter(quiz=quiz).count()
        
        correct_count = user_answers.filter(is_correct=True).count()
        answered_count = user_answers.count()
        is_finished = (answered_count >= total_questions)

        result_obj, created = ResultModel.objects.update_or_create(
            user=request.user,
            quiz=quiz,
            defaults={
                'total_answers': total_questions,
                'completed_answers': answered_count,
                'correct_answers': correct_count,
                'wrong_answers': answered_count - correct_count,
                'percentage': round((correct_count / total_questions * 100), 2) if total_questions > 0 else 0,
                'is_complete': is_finished
            }
        )

        return Response({
            "is_finished": is_finished
        }, status=status.HTTP_200_OK)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def result_list(request):
    quizzes = ResultModel.objects.filter(user=request.user).all()
    serializer = ResultSerializer(quizzes, many=True)
    return Response(serializer.data)


@api_view(['GET', 'DELETE'])
@permission_classes([IsAuthenticated])
def one_result(request, quiz_id):
    if request.method == 'GET':
        result = get_object_or_404(ResultModel, user=request.user, quiz=quiz_id)
        serializer = ResultSerializer(result)
        return Response(serializer.data)

    if request.method == 'DELETE':
        quiz = get_object_or_404(QuizModel, id=quiz_id)

        AnswerModel.objects.filter(user = request.user, quiz=quiz).delete()
        ResultModel.objects.filter(user = request.user, quiz=quiz).delete()

        return Response(status=status.HTTP_200_OK)
