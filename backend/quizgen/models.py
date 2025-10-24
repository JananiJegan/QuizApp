from django.db import models

class Article(models.Model):
    url = models.URLField(unique=True)
    title = models.CharField(max_length=512)
    summary = models.TextField(blank=True)
    scraped_text = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title or self.url

class RelatedTopic(models.Model):
    article = models.ForeignKey(Article, related_name='related_topics', on_delete=models.CASCADE)
    topic = models.CharField(max_length=256)

class QuizQuestion(models.Model):
    DIFFICULTY_CHOICES = [('easy','easy'),('medium','medium'),('hard','hard')]
    article = models.ForeignKey(Article, related_name='quiz', on_delete=models.CASCADE)
    question_text = models.TextField()
    answer = models.CharField(max_length=512)
    explanation = models.TextField(blank=True)
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES, default='medium')

class Option(models.Model):
    question = models.ForeignKey(QuizQuestion, related_name='options', on_delete=models.CASCADE)
    label = models.CharField(max_length=1)
    text = models.CharField(max_length=1024)
