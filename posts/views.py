from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from .models import Post


# --------------------
# LIST VIEWS
# --------------------

class PostListView(ListView):
    model = Post
    template_name = "posts/post_list.html"        # corrected
    context_object_name = "posts"

    def get_queryset(self):
        return Post.objects.filter(status="published").order_by("-created_on")


class PostDraftListView(LoginRequiredMixin, ListView):
    model = Post
    template_name = "posts/post_draft_list.html"  # corrected
    context_object_name = "posts"

    def get_queryset(self):
        return Post.objects.filter(
            status="draft",
            author=self.request.user
        ).order_by("-created_on")


class PostArchivedListView(LoginRequiredMixin, ListView):
    model = Post
    template_name = "posts/archived.html"        # corrected
    context_object_name = "posts"

    def get_queryset(self):
        return Post.objects.filter(status="archived").order_by("-created_on")


# --------------------
# DETAIL VIEW
# --------------------

class PostDetailView(DetailView):
    model = Post
    template_name = "posts/post_detail.html"     # corrected


# --------------------
# CREATE VIEW
# --------------------

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    fields = ["title", "body", "status", "subtitle"]
    template_name = "posts/new.html"             # already corrected

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


# --------------------
# UPDATE VIEW
# --------------------

class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    fields = ["title", "body", "status", "subtitle"]
    template_name = "posts/edit.html"            # corrected

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author


# --------------------
# DELETE VIEW
# --------------------

class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    template_name = "posts/post_confirm_delete.html"  # corrected
    success_url = reverse_lazy("post_list")

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author

