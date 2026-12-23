from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.views.generic import CreateView

from market.forms import MarketReviewImageCreateForm
from market.models import MarketReview, Observation


class MarketReviewImageCreateView(CreateView):
    form_class = MarketReviewImageCreateForm
    template_name = "market/market_review_image/create.html"

    def dispatch(self, request, *args, **kwargs):
        self.observation = get_object_or_404(
            Observation,
            pk=self.kwargs["observation_id"],
        )

        self.market_review = get_object_or_404(
            MarketReview,
            pk=self.kwargs["review_id"],
            observation=self.observation,
        )

        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.market_review = self.market_review
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation"] = self.observation
        context["market_review"] = self.market_review
        return context

    def get_success_url(self):
        return reverse(
            "market:observation-detail",
            kwargs={"pk": self.observation.pk},
        )