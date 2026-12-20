
from django.db import models

from market.constants import AssetClass
from .common import BaseModel


class Instrument(BaseModel):
    symbol = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="Symbol",
    )
    name = models.CharField(
        max_length=255,
        verbose_name="Name",
    )
    asset_class = models.CharField(
        max_length=20,
        choices=AssetClass.choices,
        verbose_name="Asset Class",
    )
    market = models.CharField(
        max_length=100,
        verbose_name="Market",
    )
    base_currency = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="Base Currency",
    )
    quote_currency = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="Quote Currency",
    )

    class Meta:
        verbose_name = "Instrument"
        verbose_name_plural = "Instruments"
        ordering = ["symbol"]

    def __str__(self):
        return self.symbol
