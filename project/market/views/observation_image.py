
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    UpdateView,
)

from market.forms import ObservationImageCreateForm
from market.models import Observation, ObservationImage


class ObservationImageCreateView(CreateView):
    form_class = ObservationImageCreateForm
    template_name = "market/observation_image/form.html"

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


class ObservationImageUpdateView(UpdateView):
    model = ObservationImage
    form_class = ObservationImageCreateForm
    template_name = "market/observation_image/form.html"
    context_object_name = "observation_image"

    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return ObservationImage.objects.filter(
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


class ObservationImageDetailView(DetailView):
    model = ObservationImage
    template_name = "market/observation_image/detail.html"
    context_object_name = "observation_image"

    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return ObservationImage.objects.filter(
            observation=self.observation,
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation"] = self.observation
        return context


class ObservationImageDeleteView(DeleteView):
    model = ObservationImage
    template_name = "market/observation_image/delete.html"
    context_object_name = "observation_image"

    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return ObservationImage.objects.filter(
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
