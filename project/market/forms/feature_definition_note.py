from django import forms

from market.models import FeatureDefinitionNote


class FeatureDefinitionNoteCreateForm(forms.ModelForm):
    class Meta:
        model = FeatureDefinitionNote
        fields = [
            "title",
            "content",
        ]

        widgets = {
            "content": forms.Textarea(
                attrs={"rows": 5},
            ),
        }