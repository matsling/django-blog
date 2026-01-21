from django.shortcuts import render
from django.views.generic import ListView, DetailView
from django.utils import timezone

from .models import BlogPost, PostTag

# Create your views here.
class BlogPostListView(ListView):
    model = BlogPost
    template_name = "blog/index.html"
    context_object_name = "post_list"

    def get_queryset(self):
        return BlogPost.objects.filter(pub_date__lte=timezone.now()).order_by("-pub_date")

class PostTagListView(ListView):
    model = PostTag
    template_name = "blog/tag_index.html"
    context_object_name = "tag_list"

    def get_queryset(self):
        return PostTag.objects.order_by("tag")

class BlogPostDetailView(DetailView):
    model = BlogPost
    template_name = "blog/post.html"

class PostsByTagDetailView(DetailView):
    model = PostTag
    template_name = "blog/post_by_tag.html"
    context_object_name = "post_list"