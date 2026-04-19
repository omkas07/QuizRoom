from django.urls import path
from .views import AnswerAPIView
from . import views

urlpatterns = [
    path('results/', views.result_list, name='results-list'),
    path('results/<int:quiz_id>/', views.one_result, name='quiz-results'),
    path('<int:quiz_id>/questions/<int:question_id>/choices/<int:choice_id>/answer/', 
         AnswerAPIView.as_view(), name='answer-submit'),
]