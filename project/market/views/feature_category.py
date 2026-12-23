from django.urls import reverse
from django.views.generic import CreateView

from market.forms import FeatureCategoryCreateForm
from market.models import FeatureCategory


class FeatureCategoryCreateView(CreateView):
    model = FeatureCategory
    form_class = FeatureCategoryCreateForm
    template_name = "market/feature_category/create.html"

    def get_success_url(self):
        return reverse("market:feature-category-list")