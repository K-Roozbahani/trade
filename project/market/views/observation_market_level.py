
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    UpdateView,
)

from market.forms import ObservationMarketLevelCreateForm
from market.models import (
    ObservationMarketLevel,
    ObservationTimeframe,
)


class ObservationMarketLevelCreateView(CreateView):
    form_class = ObservationMarketLevelCreateForm
    template_name = "market/observation_market_level/form.html"

    def dispatch(self, request, *args, **kwargs):
        self.observation_timeframe = get_object_or_404(
            ObservationTimeframe.objects.select_related(
                "observation",
                "timeframe",
            ),
            pk=self.kwargs["timeframe_id"],
            observation_id=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.observation_timeframe = self.observation_timeframe
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation"] = self.observation_timeframe.observation
        context["observation_timeframe"] = self.observation_timeframe
        return context

    def get_success_url(self):
        return reverse(
            "market:observation-detail",
            kwargs={"pk": self.observation_timeframe.observation_id},
        )


class ObservationMarketLevelUpdateView(UpdateView):
    model = ObservationMarketLevel
    form_class = ObservationMarketLevelCreateForm
    template_name = "market/observation_market_level/form.html"
    context_object_name = "observation_market_level"

    def dispatch(self, request, *args, **kwargs):
        self.observation_timeframe = get_object_or_404(
            ObservationTimeframe,
            pk=self.kwargs["timeframe_id"],
            observation_id=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return ObservationMarketLevel.objects.filter(
            observation_timeframe=self.observation_timeframe,
        ).select_related("market_level")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation"] = self.observation_timeframe.observation
        context["observation_timeframe"] = self.observation_timeframe
        context["is_update"] = True
        return context

    def get_success_url(self):
        return reverse(
            "market:observation-detail",
            kwargs={"pk": self.observation_timeframe.observation_id},
        )


class ObservationMarketLevelDetailView(DetailView):
    model = ObservationMarketLevel
    template_name = "market/observation_market_level/detail.html"
    context_object_name = "observation_market_level"

    def dispatch(self, request, *args, **kwargs):
        self.observation_timeframe = get_object_or_404(
            ObservationTimeframe,
            pk=self.kwargs["timeframe_id"],
            observation_id=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return ObservationMarketLevel.objects.filter(
            observation_timeframe=self.observation_timeframe,
        ).select_related("market_level")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation"] = self.observation_timeframe.observation
        context["observation_timeframe"] = self.observation_timeframe
        return context


class ObservationMarketLevelDeleteView(DeleteView):
    model = ObservationMarketLevel
    template_name = "market/observation_market_level/delete.html"
    context_object_name = "observation_market_level"

    def dispatch(self, request, *args, **kwargs):
        self.observation_timeframe = get_object_or_404(
            ObservationTimeframe,
            pk=self.kwargs["timeframe_id"],
            observation_id=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return ObservationMarketLevel.objects.filter(
            observation_timeframe=self.observation_timeframe,
        ).select_related("market_level")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation"] = self.observation_timeframe.observation
        context["observation_timeframe"] = self.observation_timeframe
        return context

    def get_success_url(self):
        return reverse(
            "market:observation-detail",
            kwargs={"pk": self.observation_timeframe.observation_id},
        )
