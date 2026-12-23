from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import CreateView

from market.forms import ObservationTimeframeImageCreateForm
from market.models import ObservationTimeframe


class ObservationTimeframeImageCreateView(CreateView):
    form_class = ObservationTimeframeImageCreateForm
    template_name = "market/observation_timeframe_image/create.html"

    def dispatch(self, request, *args, **kwargs):
        self.observation_timeframe = get_object_or_404(
            ObservationTimeframe,
            pk=self.kwargs["timeframe_id"],
            observation_id=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.observation_timeframe = self.observation_timeframe
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation_timeframe"] = self.observation_timeframe
        context["observation"] = self.observation_timeframe.observation
        return context

    def get_success_url(self):
        return reverse(
            "market:observation-detail",
            kwargs={"pk": self.observation_timeframe.observation_id},
        )