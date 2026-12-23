from django import forms

from market.models import Timeframe


class TimeframeCreateForm(forms.ModelForm):
    class Meta:
        model = Timeframe
        fields = [
            "name",
            "code",
        ]