from django import forms

from market.models import FeatureDefinitionTag


class FeatureDefinitionTagCreateForm(forms.ModelForm):
    class Meta:
        model = FeatureDefinitionTag
        fields = [
            "tag",
        ]