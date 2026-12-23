from django.urls import reverse
from django.views.generic import CreateView

from market.forms import MarketLevelCreateForm
from market.models import MarketLevel


class MarketLevelCreateView(CreateView):
    model = MarketLevel
    form_class = MarketLevelCreateForm
    template_name = "market/market_level/create.html"

    def get_success_url(self):
        return reverse("market:market-level-list")