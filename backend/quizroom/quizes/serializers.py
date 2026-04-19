from rest_framework import serializers
from .models import QuizModel, QuestionModel, ChoiceModel

class QuizCreateSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = QuizModel
        fields = ('id', 'owner', 'title', 'created_at')

    def create(self, validated_data):
        return QuizModel.objects.create(**validated_data)

class QuestionCreateSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    question = serializers.CharField()

    def create(self, validated_data):
        return QuestionModel.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        instance.question = validated_data.get('question', instance.question)
        instance.save()
        return instance

class ChoiceCreateSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    choice_text = serializers.CharField()
    is_correct = serializers.BooleanField(default=False)

    def create(self, validated_data):
        return ChoiceModel.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        instance.choice_text = validated_data.get('choice_text', instance.choice_text)
        instance.is_correct = validated_data.get('is_correct', instance.is_correct)
        instance.save()
        return instance
