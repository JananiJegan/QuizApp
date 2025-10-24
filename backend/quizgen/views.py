from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Article, QuizQuestion, Option, RelatedTopic
from .serializers import ArticleSerializer
from django.shortcuts import get_object_or_404
from .scraper import scrape_wikipedia
from .llm import generate_quiz_from_text
import traceback

@api_view(['POST'])
def generate_quiz(request):
    url = request.data.get('url')
    if not url:
        return Response({'error':'url required'}, status=status.HTTP_400_BAD_REQUEST)
    article, created = Article.objects.get_or_create(url=url)
    if created or not article.scraped_text:
        try:
            title, summary, text, sections = scrape_wikipedia(url)
            article.title = title
            article.summary = summary
            article.scraped_text = text
            article.save()
            quiz_obj = generate_quiz_from_text(text, title=title, num_qs=6)
            article.quiz.all().delete()
            article.related_topics.all().delete()
            for topic in quiz_obj.get('related_topics', []):
                RelatedTopic.objects.create(article=article, topic=topic)
            for q in quiz_obj.get('quiz', []):
                qdb = QuizQuestion.objects.create(
                    article=article,
                    question_text=q.get('question'),
                    answer=q.get('answer'),
                    explanation=q.get('explanation',''),
                    difficulty=q.get('difficulty','medium'),
                )
                opts = q.get('options', [])
                labels = ['A','B','C','D']
                for i, opt in enumerate(opts):
                    Option.objects.create(question=qdb, label=labels[i], text=opt)
        except Exception as e:
            traceback.print_exc()
            return Response({'error':'failed to scrape or generate','detail':str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    serializer = ArticleSerializer(article)
    return Response(serializer.data)

@api_view(['GET'])
def history(request):
    qs = Article.objects.all().order_by('-created_at')
    serializer = ArticleSerializer(qs, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)
    serializer = ArticleSerializer(article)
    return Response(serializer.data)
