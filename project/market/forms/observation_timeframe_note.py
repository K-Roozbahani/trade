from django import forms

from market.models import ObservationTimeframeNote


class ObservationTimeframeNoteCreateForm(forms.ModelForm):
    class Meta:
        model = ObservationTimeframeNote
        fields = [
            "title",
            "content",
        ]

        widgets = {
            "content": forms.Textarea(
                attrs={"rows": 5},
            ),
        }