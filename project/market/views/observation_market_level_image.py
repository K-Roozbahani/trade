from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import CreateView

from market.forms import ObservationMarketLevelImageCreateForm
from market.models import ObservationMarketLevel


class ObservationMarketLevelImageCreateView(CreateView):
    form_class = ObservationMarketLevelImageCreateForm
    template_name = "market/observation_market_level_image/create.html"

    def dispatch(self, request, *args, **kwargs):
        self.observation_market_level = get_object_or_404(
            ObservationMarketLevel,
            pk=self.kwargs["market_level_id"],
            observation_timeframe_id=self.kwargs["timeframe_id"],
            observation_timeframe__observation_id=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.observation_market_level = (
            self.observation_market_level
        )
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation_market_level"] = self.observation_market_level
        context["observation_timeframe"] = (
            self.observation_market_level.observation_timeframe
        )
        context["observation"] = (
            self.observation_market_level.observation_timeframe.observation
        )
        return context

    def get_success_url(self):
        return reverse(
            "market:observation-detail",
            kwargs={
                "pk": (
                    self.observation_market_level
                    .observation_timeframe.observation_id
                )
            },
        )