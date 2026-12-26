
from django.urls import reverse, reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from market.forms import FeatureCategoryCreateForm
from market.models import FeatureCategory


class FeatureCategoryListView(ListView):
    model = FeatureCategory
    template_name = "market/feature_category/list.html"
    context_object_name = "feature_categories"
    paginate_by = 20
    ordering = ["name"]


class FeatureCategoryDetailView(DetailView):
    model = FeatureCategory
    template_name = "market/feature_category/detail.html"
    context_object_name = "feature_category"


class FeatureCategoryCreateView(CreateView):
    model = FeatureCategory
    form_class = FeatureCategoryCreateForm
    template_name = "market/feature_category/create.html"

    def get_success_url(self):
        return reverse("market:feature-category-list")


class FeatureCategoryUpdateView(UpdateView):
    model = FeatureCategory
    form_class = FeatureCategoryCreateForm
    template_name = "market/feature_category/update.html"
    context_object_name = "feature_category"
    success_url = reverse_lazy("market:feature-category-list")


class FeatureCategoryDeleteView(DeleteView):
    model = FeatureCategory
    template_name = "market/feature_category/delete.html"
    context_object_name = "feature_category"
    success_url = reverse_lazy("market:feature-category-list")
