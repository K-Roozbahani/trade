from django import forms

from market.models import MarketReviewImage


class MarketReviewImageCreateForm(forms.ModelForm):
    class Meta:
        model = MarketReviewImage
        fields = [
            "image",
        ]