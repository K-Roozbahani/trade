
from django import forms

from market.models import Observation


class ObservationCreateForm(forms.ModelForm):
    class Meta:
        model = Observation
        fields = [
            "instrument",
            "observed_at",
            "current_price",
            "market_session",
            "market_condition",
        ]

        widgets = {
            "observed_at": forms.DateTimeInput(
                attrs={"type": "datetime-local"},
                format="%Y-%m-%dT%H:%M",
            ),
            "current_price": forms.NumberInput(
                attrs={"step": "any"},
            ),
        }
