from django import forms

from market.models import FeatureCategory


class FeatureCategoryCreateForm(forms.ModelForm):
    class Meta:
        model = FeatureCategory
        fields = [
            "name",
            "description",
            "ordering",
        ]

        widgets = {
            "description": forms.Textarea(
                attrs={"rows": 4},
            ),
        }