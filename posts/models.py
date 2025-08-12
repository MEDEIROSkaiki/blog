from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    hashtags = models.TextField()
    topic = models.TextField()

    def __str__(self):
        return self.title