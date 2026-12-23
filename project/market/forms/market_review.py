from django import forms

from market.models import MarketReview


class MarketReviewCreateForm(forms.ModelForm):
    class Meta:
        model = MarketReview
        fields = [
            "observation_timeframe",
            "reviewed_at",
            "start_price",
            "end_price",
            "highest_price",
            "lowest_price",
            "actual_direction",
        ]

        widgets = {
            "reviewed_at": forms.DateTimeInput(
                attrs={"type": "datetime-local"},
                format="%Y-%m-%dT%H:%M",
            ),
        }