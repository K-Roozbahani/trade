
from django.db import models

from market.constants import AssetClass
from .common import BaseModel


class Instrument(BaseModel):
    symbol = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="نماد معاملاتی",
    )
    name = models.CharField(
        max_length=255,
        verbose_name="نام نماد",
    )
    asset_class = models.CharField(
        max_length=20,
        choices=AssetClass.choices,
        verbose_name="دسته دارایی",
    )
    market = models.CharField(
        max_length=100,
        verbose_name="بازار",
    )
    base_currency = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="ارز پایه",
    )
    quote_currency = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="ارز مظنه",
    )

    class Meta:
        verbose_name = "نماد معاملاتی"
        verbose_name_plural = "نمادهای معاملاتی"
        ordering = ["symbol"]

    def __str__(self):
        return self.symbol
