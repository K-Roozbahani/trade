
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    UpdateView,
)

from market.forms import ObservationTimeframeNoteCreateForm
from market.models import (
    ObservationTimeframe,
    ObservationTimeframeNote,
)


class ObservationTimeframeNoteCreateView(CreateView):
    form_class = ObservationTimeframeNoteCreateForm
    template_name = "market/observation_timeframe_note/form.html"

    def dispatch(self, request, *args, **kwargs):
        self.observation_timeframe = get_object_or_404(
            ObservationTimeframe.objects.select_related(
                "observation",
                "timeframe",
            ),
            pk=self.kwargs["timeframe_id"],
            observation_id=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.observation_timeframe = self.observation_timeframe
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation"] = self.observation_timeframe.observation
        context["observation_timeframe"] = self.observation_timeframe
        return context

    def get_success_url(self):
        return reverse(
            "market:observation-detail",
            kwargs={"pk": self.observation_timeframe.observation_id},
        )


class ObservationTimeframeNoteUpdateView(UpdateView):
    model = ObservationTimeframeNote
    form_class = ObservationTimeframeNoteCreateForm
    template_name = "market/observation_timeframe_note/form.html"
    context_object_name = "observation_timeframe_note"

    def dispatch(self, request, *args, **kwargs):
        self.observation_timeframe = get_object_or_404(
            ObservationTimeframe,
            pk=self.kwargs["timeframe_id"],
            observation_id=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return ObservationTimeframeNote.objects.filter(
            observation_timeframe=self.observation_timeframe,
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation"] = self.observation_timeframe.observation
        context["observation_timeframe"] = self.observation_timeframe
        context["is_update"] = True
        return context

    def get_success_url(self):
        return reverse(
            "market:observation-detail",
            kwargs={"pk": self.observation_timeframe.observation_id},
        )


class ObservationTimeframeNoteDetailView(DetailView):
    model = ObservationTimeframeNote
    template_name = "market/observation_timeframe_note/detail.html"
    context_object_name = "observation_timeframe_note"

    def dispatch(self, request, *args, **kwargs):
        self.observation_timeframe = get_object_or_404(
            ObservationTimeframe,
            pk=self.kwargs["timeframe_id"],
            observation_id=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return ObservationTimeframeNote.objects.filter(
            observation_timeframe=self.observation_timeframe,
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation"] = self.observation_timeframe.observation
        context["observation_timeframe"] = self.observation_timeframe
        return context


class ObservationTimeframeNoteDeleteView(DeleteView):
    model = ObservationTimeframeNote
    template_name = "market/observation_timeframe_note/delete.html"
    context_object_name = "observation_timeframe_note"

    def dispatch(self, request, *args, **kwargs):
        self.observation_timeframe = get_object_or_404(
            ObservationTimeframe,
            pk=self.kwargs["timeframe_id"],
            observation_id=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return ObservationTimeframeNote.objects.filter(
            observation_timeframe=self.observation_timeframe,
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation"] = self.observation_timeframe.observation
        context["observation_timeframe"] = self.observation_timeframe
        return context

    def get_success_url(self):
        return reverse(
            "market:observation-detail",
            kwargs={"pk": self.observation_timeframe.observation_id},
        )
