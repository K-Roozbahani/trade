from django import forms

from market.models import Instrument


class InstrumentCreateForm(forms.ModelForm):
    class Meta:
        model = Instrument
        fields = [
            "symbol",
            "name",
            "asset_class",
            "market",
            "base_currency",
            "quote_currency",
        ]