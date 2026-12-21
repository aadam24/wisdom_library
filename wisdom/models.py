from django.db import models

# Create your models here.
class Quote(models.Model):
    content = models.CharField(max_length=1000)
    author = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'"{self.content}" - {self.author} - ({self.category})'