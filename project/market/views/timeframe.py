from django.urls import reverse
from django.views.generic import CreateView

from market.forms import TimeframeCreateForm
from market.models import Timeframe


class TimeframeCreateView(CreateView):
    model = Timeframe
    form_class = TimeframeCreateForm
    template_name = "market/timeframe/create.html"

    def get_success_url(self):
        return reverse("market:timeframe-list")