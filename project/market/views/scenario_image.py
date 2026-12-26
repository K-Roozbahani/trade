
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    UpdateView,
)

from market.forms import ScenarioImageCreateForm
from market.models import Scenario, ScenarioImage, Observation


class ScenarioImageBaseView:
    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=kwargs["observation_id"],
        )

        self.scenario = get_object_or_404(
            Scenario.objects.select_related("observation"),
            pk=kwargs["scenario_id"],
            observation=self.observation,
        )

        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return ScenarioImage.objects.filter(
            scenario=self.scenario,
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            "observation": self.observation,
            "scenario": self.scenario,
        })
        return context

    def get_success_url(self):
        return reverse(
            "market:observation-detail",
            kwargs={"pk": self.observation.pk},
        )


class ScenarioImageCreateView(
    ScenarioImageBaseView,
    CreateView,
):
    model = ScenarioImage
    form_class = ScenarioImageCreateForm
    template_name = "market/scenario_image/form.html"

    def form_valid(self, form):
        form.instance.scenario = self.scenario
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["is_update"] = False
        return context


class ScenarioImageUpdateView(
    ScenarioImageBaseView,
    UpdateView,
):
    model = ScenarioImage
    form_class = ScenarioImageCreateForm
    template_name = "market/scenario_image/form.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["is_update"] = True
        return context


class ScenarioImageDetailView(
    ScenarioImageBaseView,
    DetailView,
):
    model = ScenarioImage
    template_name = "market/scenario_image/detail.html"
    context_object_name = "scenario_image"


class ScenarioImageDeleteView(
    ScenarioImageBaseView,
    DeleteView,
):
    model = ScenarioImage
    template_name = "market/scenario_image/delete.html"
