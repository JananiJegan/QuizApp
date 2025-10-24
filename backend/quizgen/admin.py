from django.contrib import admin
from .models import Article, QuizQuestion, Option, RelatedTopic
admin.site.register(Article)
admin.site.register(QuizQuestion)
admin.site.register(Option)
admin.site.register(RelatedTopic)
