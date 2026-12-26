
from django.urls import reverse, reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from market.forms import MarketLevelCreateForm
from market.models import MarketLevel


class MarketLevelListView(ListView):
    model = MarketLevel
    template_name = "market/market_level/list.html"
    context_object_name = "market_levels"
    paginate_by = 20
    ordering = ["name"]


class MarketLevelDetailView(DetailView):
    model = MarketLevel
    template_name = "market/market_level/detail.html"
    context_object_name = "market_level"


class MarketLevelCreateView(CreateView):
    model = MarketLevel
    form_class = MarketLevelCreateForm
    template_name = "market/market_level/create.html"

    def get_success_url(self):
        return reverse("market:market-level-list")


class MarketLevelUpdateView(UpdateView):
    model = MarketLevel
    form_class = MarketLevelCreateForm
    template_name = "market/market_level/update.html"
    context_object_name = "market_level"
    success_url = reverse_lazy("market:market-level-list")


class MarketLevelDeleteView(DeleteView):
    model = MarketLevel
    template_name = "market/market_level/delete.html"
    context_object_name = "market_level"
    success_url = reverse_lazy("market:market-level-list")
