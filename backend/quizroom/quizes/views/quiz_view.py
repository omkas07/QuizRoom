from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from ..models import QuizModel
from ..serializers import QuizCreateSerializer
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def quizzes_list(request):
    if request.method == 'GET':
        quizzes = QuizModel.objects.all()
        serializer = QuizCreateSerializer(quizzes, many=True)
        return Response(serializer.data)
    
    if request.method == 'POST':
        serializer = QuizCreateSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save(owner=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def quiz_detail(request, quiz_id):
    
    quiz = get_object_or_404(QuizModel, id=quiz_id)
    
    if request.method in ['PUT', 'DELETE'] and quiz.owner != request.user:
        return Response(status=status.HTTP_403_FORBIDDEN)

    if request.method == 'GET':
        serializer = QuizCreateSerializer(quiz)
        return Response(serializer.data)
    
    if request.method == 'PUT':
        serializer = QuizCreateSerializer(instance=quiz, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(status=status.HTTP_400_BAD_REQUEST)
    
    if request.method == 'DELETE':
        quiz.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)