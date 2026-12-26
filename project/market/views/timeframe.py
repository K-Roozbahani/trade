
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from market.forms import TimeframeCreateForm
from market.models import Timeframe


class TimeframeListView(ListView):
    model = Timeframe
    template_name = "market/timeframe/list.html"
    context_object_name = "timeframes"
    paginate_by = 20
    ordering = ["name"]


class TimeframeDetailView(DetailView):
    model = Timeframe
    template_name = "market/timeframe/detail.html"
    context_object_name = "timeframe"


class TimeframeCreateView(CreateView):
    model = Timeframe
    form_class = TimeframeCreateForm
    template_name = "market/timeframe/create.html"
    success_url = reverse_lazy("market:timeframe-list")


class TimeframeUpdateView(UpdateView):
    model = Timeframe
    form_class = TimeframeCreateForm
    template_name = "market/timeframe/update.html"
    context_object_name = "timeframe"
    success_url = reverse_lazy("market:timeframe-list")


class TimeframeDeleteView(DeleteView):
    model = Timeframe
    template_name = "market/timeframe/delete.html"
    context_object_name = "timeframe"
    success_url = reverse_lazy("market:timeframe-list")
