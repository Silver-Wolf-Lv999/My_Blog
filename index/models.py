from django.db import models
from django.utils import timezone

# Create your models here.


class Article(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    pub_date = models.DateTimeField("date published", default=timezone.now)

    def __str__(self) -> str:
        return self.title


class Project(models.Model):
    title = models.CharField(max_length=100)
    introduction = models.CharField(max_length=200)
    star = models.IntegerField(default=0)
    arctive = models.BooleanField(default=False)

    def __str__(self) -> str:
        return self.title
