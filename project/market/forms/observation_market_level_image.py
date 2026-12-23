from django import forms

from market.models import ObservationMarketLevelImage


class ObservationMarketLevelImageCreateForm(forms.ModelForm):
    class Meta:
        model = ObservationMarketLevelImage
        fields = [
            "image",
        ]