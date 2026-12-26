
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    UpdateView,
)

from market.forms import ScenarioCreateForm
from market.models import Observation, Scenario


class ScenarioCreateView(CreateView):
    form_class = ScenarioCreateForm
    template_name = "market/scenario/form.html"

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


class ScenarioUpdateView(UpdateView):
    model = Scenario
    form_class = ScenarioCreateForm
    template_name = "market/scenario/form.html"
    context_object_name = "scenario"

    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return Scenario.objects.filter(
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


class ScenarioDetailView(DetailView):
    model = Scenario
    template_name = "market/scenario/detail.html"
    context_object_name = "scenario"

    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return Scenario.objects.filter(
            observation=self.observation,
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation"] = self.observation
        return context


class ScenarioDeleteView(DeleteView):
    model = Scenario
    template_name = "market/scenario/delete.html"
    context_object_name = "scenario"

    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return Scenario.objects.filter(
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
