
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import (
    CreateView,
    DeleteView,
    UpdateView,
    DetailView
)

from market.forms import ObservationTimeframeCreateForm
from market.models import Observation, ObservationTimeframe


class ObservationTimeframeCreateView(CreateView):
    form_class = ObservationTimeframeCreateForm
    template_name = "market/observation_timeframe/form.html"

    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.observation = self.observation
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation"] = self.observation
        return context

    def get_success_url(self):
        return reverse(
            "market:observation-detail",
            kwargs={"pk": self.observation.pk},
        )


class ObservationTimeframeUpdateView(UpdateView):
    model = ObservationTimeframe
    form_class = ObservationTimeframeCreateForm
    template_name = "market/observation_timeframe/update.html"
    context_object_name = "observation_timeframe"

    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return ObservationTimeframe.objects.filter(
            observation=self.observation,
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation"] = self.observation
        context["is_update"] = True
        return context

    def get_success_url(self):
        return reverse(
            "market:observation-detail",
            kwargs={"pk": self.observation.pk},
        )


class ObservationTimeframeDeleteView(DeleteView):
    model = ObservationTimeframe
    template_name = "market/observation_timeframe/form.html"
    context_object_name = "observation_timeframe"

    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return ObservationTimeframe.objects.filter(
            observation=self.observation,
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation"] = self.observation
        return context

    def get_success_url(self):
        return reverse(
            "market:observation-detail",
            kwargs={"pk": self.observation.pk},
        )



class ObservationTimeframeDetailView(DetailView):
    model = ObservationTimeframe
    template_name = "market/observation_timeframe/detail.html"
    context_object_name = "observation_timeframe"

    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return ObservationTimeframe.objects.filter(
            observation=self.observation,
        ).select_related("timeframe")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation"] = self.observation
        return context
