
from django.urls import reverse, reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from market.forms import FeatureDefinitionCreateForm
from market.models import FeatureDefinition


class FeatureDefinitionListView(ListView):
    model = FeatureDefinition
    template_name = "market/feature_definition/list.html"
    context_object_name = "feature_definitions"
    paginate_by = 20
    ordering = ["name"]


class FeatureDefinitionDetailView(DetailView):
    model = FeatureDefinition
    template_name = "market/feature_definition/detail.html"
    context_object_name = "feature_definition"


class FeatureDefinitionCreateView(CreateView):
    model = FeatureDefinition
    form_class = FeatureDefinitionCreateForm
    template_name = "market/feature_definition/create.html"

    def get_success_url(self):
        return reverse("market:feature-definition-list")


class FeatureDefinitionUpdateView(UpdateView):
    model = FeatureDefinition
    form_class = FeatureDefinitionCreateForm
    template_name = "market/feature_definition/update.html"
    context_object_name = "feature_definition"
    success_url = reverse_lazy("market:feature-definition-list")


class FeatureDefinitionDeleteView(DeleteView):
    model = FeatureDefinition
    template_name = "market/feature_definition/delete.html"
    context_object_name = "feature_definition"
    success_url = reverse_lazy("market:feature-definition-list")
