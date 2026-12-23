from django import forms

from market.models import MarketReviewNote


class MarketReviewNoteCreateForm(forms.ModelForm):
    class Meta:
        model = MarketReviewNote
        fields = [
            "title",
            "content",
        ]

        widgets = {
            "content": forms.Textarea(
                attrs={"rows": 5},
            ),
        }