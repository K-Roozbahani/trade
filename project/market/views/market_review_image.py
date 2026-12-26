
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    UpdateView,
)

from market.forms import MarketReviewImageCreateForm
from market.models import MarketReview, MarketReviewImage, Observation


class MarketReviewImageBaseView:
    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=kwargs["observation_id"],
        )

        self.market_review = get_object_or_404(
            MarketReview.objects.select_related(
                "observation",
                "observation_timeframe__timeframe",
            ),
            pk=kwargs["market_review_id"],
            observation=self.observation,
        )

        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return MarketReviewImage.objects.filter(
            market_review=self.market_review,
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            "observation": self.observation,
            "market_review": self.market_review,
        })
        return context

    def get_success_url(self):
        return reverse(
            "market:observation-detail",
            kwargs={"pk": self.observation.pk},
        )


class MarketReviewImageCreateView(
    MarketReviewImageBaseView,
    CreateView,
):
    model = MarketReviewImage
    form_class = MarketReviewImageCreateForm
    template_name = "market/market_review_image/form.html"

    def form_valid(self, form):
        form.instance.market_review = self.market_review
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["is_update"] = False
        return context


class MarketReviewImageUpdateView(
    MarketReviewImageBaseView,
    UpdateView,
):
    model = MarketReviewImage
    form_class = MarketReviewImageCreateForm
    template_name = "market/market_review_image/form.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["is_update"] = True
        return context


class MarketReviewImageDetailView(
    MarketReviewImageBaseView,
    DetailView,
):
    model = MarketReviewImage
    template_name = "market/market_review_image/detail.html"
    context_object_name = "market_review_image"


class MarketReviewImageDeleteView(
    MarketReviewImageBaseView,
    DeleteView,
):
    model = MarketReviewImage
    template_name = "market/market_review_image/delete.html"
