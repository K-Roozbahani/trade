
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    UpdateView,
)

from market.forms import ObservationFeatureImageCreateForm
from market.models import (
    ObservationFeature,
    ObservationFeatureImage,
)


class ObservationFeatureImageBaseView:
    def dispatch(self, request, *args, **kwargs):
        self.observation_feature = get_object_or_404(
            ObservationFeature.objects.select_related(
                "observation_timeframe__observation",
                "observation_timeframe__timeframe",
                "feature",
            ),
            pk=kwargs["feature_id"],
            observation_timeframe_id=kwargs["timeframe_id"],
            observation_timeframe__observation_id=kwargs["observation_id"],
        )

        self.observation_timeframe = self.observation_feature.observation_timeframe
        self.observation = self.observation_timeframe.observation

        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return ObservationFeatureImage.objects.filter(
            observation_feature=self.observation_feature,
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            "observation": self.observation,
            "observation_timeframe": self.observation_timeframe,
            "observation_feature": self.observation_feature,
        })
        return context

    def get_success_url(self):
        return reverse(
            "market:observation-detail",
            kwargs={"pk": self.observation.pk},
        )


class ObservationFeatureImageCreateView(
    ObservationFeatureImageBaseView,
    CreateView,
):
    model = ObservationFeatureImage
    form_class = ObservationFeatureImageCreateForm
    template_name = "market/observation_feature_image/form.html"

    def form_valid(self, form):
        form.instance.observation_feature = self.observation_feature
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["is_update"] = False
        return context


class ObservationFeatureImageUpdateView(
    ObservationFeatureImageBaseView,
    UpdateView,
):
    model = ObservationFeatureImage
    form_class = ObservationFeatureImageCreateForm
    template_name = "market/observation_feature_image/form.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["is_update"] = True
        return context


class ObservationFeatureImageDetailView(
    ObservationFeatureImageBaseView,
    DetailView,
):
    model = ObservationFeatureImage
    template_name = "market/observation_feature_image/detail.html"
    context_object_name = "observation_feature_image"


class ObservationFeatureImageDeleteView(
    ObservationFeatureImageBaseView,
    DeleteView,
):
    model = ObservationFeatureImage
    template_name = "market/observation_feature_image/delete.html"
