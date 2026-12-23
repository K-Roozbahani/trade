from django.urls import reverse
from django.views.generic import CreateView

from market.forms import FeatureDefinitionCreateForm
from market.models import FeatureDefinition


class FeatureDefinitionCreateView(CreateView):
    model = FeatureDefinition
    form_class = FeatureDefinitionCreateForm
    template_name = "market/feature_definition/create.html"

    def get_success_url(self):
        return reverse("market:feature-definition-list")