from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import CreateView

from market.forms import ObservationFeatureImageCreateForm
from market.models import ObservationFeature


class ObservationFeatureImageCreateView(CreateView):
    form_class = ObservationFeatureImageCreateForm
    template_name = "market/observation_feature_image/create.html"

    def dispatch(self, request, *args, **kwargs):
        self.observation_feature = get_object_or_404(
            ObservationFeature,
            pk=self.kwargs["feature_id"],
            observation_timeframe__observation_id=self.kwargs["observation_id"],
            observation_timeframe_id=self.kwargs["timeframe_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.observation_feature = self.observation_feature
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation_feature"] = self.observation_feature
        context["observation_timeframe"] = (
            self.observation_feature.observation_timeframe
        )
        context["observation"] = (
            self.observation_feature.observation_timeframe.observation
        )
        return context

    def get_success_url(self):
        return reverse(
            "market:observation-detail",
            kwargs={
                "pk": (
                    self.observation_feature
                    .observation_timeframe.observation_id
                )
            },
        )