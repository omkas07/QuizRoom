from django.urls import path

from .views import choice_view

from .views import question_view
from .views import quiz_view

urlpatterns = [
    path('', quiz_view.quizzes_list, name='quiz-list'),
    path('<int:quiz_id>/', quiz_view.quiz_detail, name='quiz-detail'),

    path('<int:quiz_id>/questions/', question_view.question_list, name='question-list'),
    path('<int:quiz_id>/questions/<int:question_id>/', question_view.update_question, name='question-update'),

    path('<int:quiz_id>/questions/<int:question_id>/choices/', choice_view.choice_list, name = 'choices-list'),
    path('<int:quiz_id>/questions/<int:question_id>/choices/<int:choice_id>/', choice_view.update_choices, name='choice-update')
]