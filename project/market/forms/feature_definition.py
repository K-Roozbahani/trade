from django import forms

from market.models import FeatureDefinition


class FeatureDefinitionCreateForm(forms.ModelForm):
    class Meta:
        model = FeatureDefinition
        fields = [
            "category",
            "name",
            "value_type",
            "options",
            "is_filterable",
        ]

        widgets = {
            "options": forms.Textarea(
                attrs={"rows": 4},
            ),
        }