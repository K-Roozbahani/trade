from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import CreateView

from market.forms import FeatureDefinitionNoteCreateForm
from market.models import FeatureDefinition


class FeatureDefinitionNoteCreateView(CreateView):
    form_class = FeatureDefinitionNoteCreateForm
    template_name = "market/feature_definition_note/create.html"

    def dispatch(self, request, *args, **kwargs):
        self.feature_definition = get_object_or_404(
            FeatureDefinition,
            pk=self.kwargs["feature_definition_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.feature_definition = self.feature_definition
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["feature_definition"] = self.feature_definition
        return context

    def get_success_url(self):
        return reverse("market:feature-definition-list")