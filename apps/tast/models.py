from django.db import models

class Article(models.Model):
    title = models.CharField(max_length=255)

    def __str__(self):
        return self.title
    
class Comment(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='comments', verbose_name='артикул', blank=True, null=True)
    username = models.CharField(max_length=150, verbose_name='имя пользователя')
    message = models.TextField(verbose_name='сообщение')
    likes = models.IntegerField(default=0, verbose_name='лайки')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='дата создания')

    def __str__(self):
        return f"Comment by {self.username}"