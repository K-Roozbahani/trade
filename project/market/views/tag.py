
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from market.forms import TagCreateForm
from market.models import Tag


class TagListView(ListView):
    model = Tag
    template_name = "market/tag/list.html"
    context_object_name = "tags"
    paginate_by = 20
    ordering = ["name"]


class TagDetailView(DetailView):
    model = Tag
    template_name = "market/tag/detail.html"
    context_object_name = "tag"


class TagCreateView(CreateView):
    model = Tag
    form_class = TagCreateForm
    template_name = "market/tag/create.html"
    success_url = reverse_lazy("market:tag-list")


class TagUpdateView(UpdateView):
    model = Tag
    form_class = TagCreateForm
    template_name = "market/tag/update.html"
    context_object_name = "tag"
    success_url = reverse_lazy("market:tag-list")


class TagDeleteView(DeleteView):
    model = Tag
    template_name = "market/tag/delete.html"
    context_object_name = "tag"
    success_url = reverse_lazy("market:tag-list")
