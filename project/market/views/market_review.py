
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    UpdateView,
)

from market.forms import MarketReviewCreateForm
from market.models import MarketReview, Observation


class MarketReviewCreateView(CreateView):
    form_class = MarketReviewCreateForm
    template_name = "market/market_review/form.html"

    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields["observation_timeframe"].queryset = (
            form.fields["observation_timeframe"].queryset.filter(
                observation=self.observation,
            )
        )
        return form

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


class MarketReviewUpdateView(UpdateView):
    model = MarketReview
    form_class = MarketReviewCreateForm
    template_name = "market/market_review/form.html"
    context_object_name = "market_review"

    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return MarketReview.objects.filter(
            observation=self.observation,
        ).select_related("observation_timeframe")

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields["observation_timeframe"].queryset = (
            form.fields["observation_timeframe"].queryset.filter(
                observation=self.observation,
            )
        )
        return form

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


class MarketReviewDetailView(DetailView):
    model = MarketReview
    template_name = "market/market_review/detail.html"
    context_object_name = "market_review"

    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return MarketReview.objects.filter(
            observation=self.observation,
        ).select_related(
            "observation_timeframe",
            "observation_timeframe__timeframe",
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation"] = self.observation
        return context


class MarketReviewDeleteView(DeleteView):
    model = MarketReview
    template_name = "market/market_review/delete.html"
    context_object_name = "market_review"

    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=self.kwargs["observation_id"],
        )
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return MarketReview.objects.filter(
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
