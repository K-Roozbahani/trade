
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import CreateView

from market.forms import ObservationTagCreateForm
from market.models import Observation, ObservationTag


class ObservationTagCreateView(CreateView):
    model = ObservationTag
    form_class = ObservationTagCreateForm
    template_name = "market/observation_tag/form.html"

    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=kwargs["observation_id"],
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
