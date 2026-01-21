from django.urls import path

from .views import BlogPostListView, PostTagListView, BlogPostDetailView, PostsByTagDetailView

app_name = "blog"

urlpatterns = [
    path("", BlogPostListView.as_view(), name="post_index"),
    path("<int:pk>/", BlogPostDetailView.as_view(), name='post'),
    path("tags", PostTagListView.as_view(), name='tag_index'),
    path("tags/<int:pk>/", PostsByTagDetailView.as_view(), name="posts_by_tag"),
]