from rest_framework import serializers
from .models import Article, RelatedTopic, QuizQuestion, Option

class OptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Option
        fields = ('label','text')

class QuizQuestionSerializer(serializers.ModelSerializer):
    options = OptionSerializer(many=True, read_only=True)
    class Meta:
        model = QuizQuestion
        fields = ('id','question_text','options','answer','explanation','difficulty')

class RelatedTopicSerializer(serializers.ModelSerializer):
    class Meta:
        model = RelatedTopic
        fields = ('topic',)

class ArticleSerializer(serializers.ModelSerializer):
    quiz = QuizQuestionSerializer(many=True, read_only=True)
    related_topics = RelatedTopicSerializer(many=True, read_only=True)
    class Meta:
        model = Article
        fields = ('id','url','title','summary','scraped_text','quiz','related_topics','created_at')
