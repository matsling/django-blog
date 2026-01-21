import datetime
from django.db import models
from django.utils import timezone
from markdownx.models import MarkdownxField
from markdownx.utils import markdownify


class PostTag(models.Model):
    tag = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ["tag"]

    def __str__(self):
        return self.tag

# Create your models here.
class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    post = MarkdownxField()
    pub_date = models.DateTimeField("published on")
    tags = models.ManyToManyField(PostTag, blank=True, related_name="posts")

    @property
    def formatted_post(self):
        return markdownify(self.post)

    def __str__(self):
        return self.title
