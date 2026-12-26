
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from market.forms import InstrumentCreateForm
from market.models import Instrument


class InstrumentListView(ListView):
    model = Instrument
    template_name = "market/instrument/list.html"
    context_object_name = "instruments"
    paginate_by = 20
    ordering = ["symbol"]


class InstrumentDetailView(DetailView):
    model = Instrument
    template_name = "market/instrument/detail.html"
    context_object_name = "instrument"


class InstrumentCreateView(CreateView):
    model = Instrument
    form_class = InstrumentCreateForm
    template_name = "market/instrument/create.html"
    success_url = reverse_lazy("market:instrument-list")


class InstrumentUpdateView(UpdateView):
    model = Instrument
    form_class = InstrumentCreateForm
    template_name = "market/instrument/update.html"
    context_object_name = "instrument"
    success_url = reverse_lazy("market:instrument-list")


class InstrumentDeleteView(DeleteView):
    model = Instrument
    template_name = "market/instrument/delete.html"
    context_object_name = "instrument"
    success_url = reverse_lazy("market:instrument-list")
