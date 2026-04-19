from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from ..models import QuizModel, QuestionModel, ChoiceModel
from ..serializers import ChoiceCreateSerializer
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404

@api_view(['POST', 'GET'])
@permission_classes([IsAuthenticated])
def choice_list(request, quiz_id, question_id):

    quiz = get_object_or_404(QuizModel, id=quiz_id)
    question = get_object_or_404(QuestionModel, id=question_id, quiz=quiz)
    
    if request.method == 'POST':
        if quiz.owner != request.user:
            return Response(status=status.HTTP_403_FORBIDDEN)
        if question.choices.count() >= 5:
            return Response(status=status.HTTP_400_BAD_REQUEST)
        
        serializer = ChoiceCreateSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save(question=question)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    if request.method == 'GET':
        choices = question.choices.all()
        serializer = ChoiceCreateSerializer(choices, many=True)
        return Response(serializer.data)
    
@api_view(['PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def update_choices(request, quiz_id, question_id, choice_id):
 
    quiz = get_object_or_404(QuizModel, id=quiz_id)
    question = get_object_or_404(QuestionModel, id=question_id, quiz=quiz)
    choice = get_object_or_404(ChoiceModel, id=choice_id, question=question)
    
    if quiz.owner != request.user:
        return Response(status=status.HTTP_403_FORBIDDEN)
    
    if request.method == 'PUT':
        serializer = ChoiceCreateSerializer(instance=choice, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    if request.method == 'DELETE':
        choice.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)