from django.urls import reverse
from django.views.generic import CreateView

from market.forms import InstrumentCreateForm
from market.models import Instrument


class InstrumentCreateView(CreateView):
    model = Instrument
    form_class = InstrumentCreateForm
    template_name = "market/instrument/create.html"

    def get_success_url(self):
        return reverse("market:instrument-list")