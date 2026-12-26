
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    UpdateView,
)

from market.forms import ObservationNoteCreateForm
from market.models import Observation, ObservationNote


class ObservationNoteCreateView(CreateView):
    form_class = ObservationNoteCreateForm
    template_name = "market/observation_note/form.html"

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


class ObservationNoteUpdateView(UpdateView):
    model = ObservationNote
    form_class = ObservationNoteCreateForm
    template_name = "market/observation_note/form.html"
    context_object_name = "observation_note"

    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return ObservationNote.objects.filter(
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


class ObservationNoteDetailView(DetailView):
    model = ObservationNote
    template_name = "market/observation_note/detail.html"
    context_object_name = "observation_note"

    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return ObservationNote.objects.filter(
            observation=self.observation,
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation"] = self.observation
        return context


class ObservationNoteDeleteView(DeleteView):
    model = ObservationNote
    template_name = "market/observation_note/delete.html"
    context_object_name = "observation_note"

    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return ObservationNote.objects.filter(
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
