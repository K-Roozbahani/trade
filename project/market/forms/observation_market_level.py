from django import forms

from market.models import ObservationMarketLevel


class ObservationMarketLevelCreateForm(forms.ModelForm):
    class Meta:
        model = ObservationMarketLevel
        fields = [
            "market_level",
        ]