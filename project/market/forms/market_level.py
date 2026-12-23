from django import forms

from market.models import MarketLevel


class MarketLevelCreateForm(forms.ModelForm):
    class Meta:
        model = MarketLevel
        fields = [
            "name",
            "symbol",
            "description",
        ]

        widgets = {
            "description": forms.Textarea(
                attrs={"rows": 4},
            ),
        }