from django.urls import path
from .views import (
    PostListView,
    PostDetailView,
    PostCreateView,
    PostUpdateView,
    PostDeleteView,
    PostDraftListView,
    PostArchivedListView,
)

urlpatterns = [
    path('', PostListView.as_view(), name='post_list'),
    path('drafts/', PostDraftListView.as_view(), name='draft_list'),
    path('archived/', PostArchivedListView.as_view(), name='archived_list'),
    path('new/', PostCreateView.as_view(), name='post_new'),
    path('<int:pk>/', PostDetailView.as_view(), name='post_detail'),
    path('<int:pk>/edit/', PostUpdateView.as_view(), name='post_edit'),
    path('<int:pk>/delete/', PostDeleteView.as_view(), name='post_delete'),
]







