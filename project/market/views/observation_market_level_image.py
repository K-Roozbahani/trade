
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    UpdateView,
)

from market.forms import ObservationMarketLevelImageCreateForm
from market.models import (
    ObservationMarketLevel,
    ObservationMarketLevelImage,
)


class ObservationMarketLevelImageBaseView:
    def dispatch(self, request, *args, **kwargs):
        self.observation_market_level = get_object_or_404(
            ObservationMarketLevel.objects.select_related(
                "observation_timeframe__observation",
                "observation_timeframe__timeframe",
                "market_level",
            ),
            pk=kwargs["market_level_id"],
            observation_timeframe_id=kwargs["timeframe_id"],
            observation_timeframe__observation_id=kwargs["observation_id"],
        )

        self.observation_timeframe = (
            self.observation_market_level.observation_timeframe
        )
        self.observation = self.observation_timeframe.observation

        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return ObservationMarketLevelImage.objects.filter(
            observation_market_level=self.observation_market_level,
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            "observation": self.observation,
            "observation_timeframe": self.observation_timeframe,
            "observation_market_level": self.observation_market_level,
        })
        return context

    def get_success_url(self):
        return reverse(
            "market:observation-detail",
            kwargs={"pk": self.observation.pk},
        )


class ObservationMarketLevelImageCreateView(
    ObservationMarketLevelImageBaseView,
    CreateView,
):
    model = ObservationMarketLevelImage
    form_class = ObservationMarketLevelImageCreateForm
    template_name = "market/observation_market_level_image/form.html"

    def form_valid(self, form):
        form.instance.observation_market_level = self.observation_market_level
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["is_update"] = False
        return context


class ObservationMarketLevelImageUpdateView(
    ObservationMarketLevelImageBaseView,
    UpdateView,
):
    model = ObservationMarketLevelImage
    form_class = ObservationMarketLevelImageCreateForm
    template_name = "market/observation_market_level_image/form.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["is_update"] = True
        return context


class ObservationMarketLevelImageDetailView(
    ObservationMarketLevelImageBaseView,
    DetailView,
):
    model = ObservationMarketLevelImage
    template_name = "market/observation_market_level_image/detail.html"
    context_object_name = "observation_market_level_image"


class ObservationMarketLevelImageDeleteView(
    ObservationMarketLevelImageBaseView,
    DeleteView,
):
    model = ObservationMarketLevelImage
    template_name = "market/observation_market_level_image/delete.html"
