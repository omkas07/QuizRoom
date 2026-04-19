from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from ..models import QuizModel, QuestionModel
from ..serializers import QuestionCreateSerializer
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404

@api_view(['GET', 'POST', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def question_list(request, quiz_id):
    quiz = get_object_or_404(QuizModel, id=quiz_id)

    if request.method == 'GET':
        questions = quiz.questions.all()
        serializer = QuestionCreateSerializer(questions, many=True)
        return Response(serializer.data)
    
    if request.method == 'POST':
        if quiz.owner != request.user:
            return Response(status=status.HTTP_403_FORBIDDEN)
        
        serializer = QuestionCreateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(quiz=quiz)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def update_question(request, quiz_id, question_id):

    quiz = get_object_or_404(QuizModel, id=quiz_id)
    question = get_object_or_404(QuestionModel, id=question_id, quiz=quiz)

    if quiz.owner != request.user:
        return Response(status=status.HTTP_403_FORBIDDEN)
    
    if request.method == 'PUT':
        serializer = QuestionCreateSerializer(instance=question, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(status=status.HTTP_400_BAD_REQUEST)
    
    if request.method == 'DELETE':
        question.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

                    