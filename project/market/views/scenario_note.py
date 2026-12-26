
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    UpdateView,
)

from market.forms import ScenarioNoteCreateForm
from market.models import Observation, Scenario, ScenarioNote


class ScenarioNoteBaseView:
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
        return ScenarioNote.objects.filter(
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


class ScenarioNoteCreateView(
    ScenarioNoteBaseView,
    CreateView,
):
    model = ScenarioNote
    form_class = ScenarioNoteCreateForm
    template_name = "market/scenario_note/form.html"

    def form_valid(self, form):
        form.instance.scenario = self.scenario
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["is_update"] = False
        return context


class ScenarioNoteUpdateView(
    ScenarioNoteBaseView,
    UpdateView,
):
    model = ScenarioNote
    form_class = ScenarioNoteCreateForm
    template_name = "market/scenario_note/form.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["is_update"] = True
        return context


class ScenarioNoteDetailView(
    ScenarioNoteBaseView,
    DetailView,
):
    model = ScenarioNote
    template_name = "market/scenario_note/detail.html"
    context_object_name = "scenario_note"


class ScenarioNoteDeleteView(
    ScenarioNoteBaseView,
    DeleteView,
):
    model = ScenarioNote
    template_name = "market/scenario_note/delete.html"
