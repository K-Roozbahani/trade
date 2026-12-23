from django import forms

from market.models import ObservationMarketLevelNote


class ObservationMarketLevelNoteCreateForm(forms.ModelForm):
    class Meta:
        model = ObservationMarketLevelNote
        fields = [
            "title",
            "content",
        ]

        widgets = {
            "content": forms.Textarea(
                attrs={"rows": 5},
            ),
        }