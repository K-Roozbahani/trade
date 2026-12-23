from django import forms

from market.models import ObservationTimeframe


class ObservationTimeframeCreateForm(forms.ModelForm):
    class Meta:
        model = ObservationTimeframe
        fields = [
            "timeframe",
            "direction",
        ]