from django.contrib import admin
from .models import BlogPost, PostTag

# Register your models here.
admin.site.register(BlogPost)
admin.site.register(PostTag)