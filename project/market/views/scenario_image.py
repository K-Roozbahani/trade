from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import CreateView

from market.forms import ScenarioImageCreateForm
from market.models import Observation, Scenario


class ScenarioImageCreateView(CreateView):
    form_class = ScenarioImageCreateForm
    template_name = "market/scenario_image/create.html"

    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=self.kwargs["observation_id"],
        )

        self.scenario = get_object_or_404(
            Scenario,
            pk=self.kwargs["scenario_id"],
            observation=self.observation,
        )

        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.scenario = self.scenario
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation"] = self.observation
        context["scenario"] = self.scenario
        return context

    def get_success_url(self):
        return reverse(
            "market:observation-detail",
            kwargs={"pk": self.observation.pk},
        )