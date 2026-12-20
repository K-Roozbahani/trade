
from django.db import models

from market.constants import MarketCondition, MarketSession
from .common import BaseImage, BaseModel, BaseNote


class Observation(BaseModel):
    instrument = models.ForeignKey(
        "market.Instrument",
        on_delete=models.PROTECT,
        related_name="observations",
        verbose_name="نماد معاملاتی",
    )
    observed_at = models.DateTimeField(
        verbose_name="زمان مشاهده",
    )
    current_price = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        verbose_name="قیمت فعلی",
    )
    market_session = models.CharField(
        max_length=20,
        choices=MarketSession.choices,
        blank=True,
        null=True,
        verbose_name="سشن بازار",
    )
    market_condition = models.CharField(
        max_length=20,
        choices=MarketCondition.choices,
        verbose_name="وضعیت بازار",
    )
    tags = models.ManyToManyField(
        "market.Tag",
        through="market.ObservationTag",
        related_name="observations",
        verbose_name="برچسب‌ها",
    )

    class Meta:
        verbose_name = "مشاهده بازار"
        verbose_name_plural = "مشاهدات بازار"
        ordering = ["-observed_at"]

    def __str__(self):
        return f"{self.instrument.symbol} - {self.observed_at}"


class ObservationImage(BaseImage):
    observation = models.ForeignKey(
        Observation,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="مشاهده بازار",
    )

    class Meta:
        verbose_name = "تصویر مشاهده"
        verbose_name_plural = "تصاویر مشاهده"

    def __str__(self):
        return f"تصویر {self.observation}"


class ObservationNote(BaseNote):
    observation = models.ForeignKey(
        Observation,
        on_delete=models.CASCADE,
        related_name="notes",
        verbose_name="مشاهده بازار",
    )

    class Meta:
        verbose_name = "یادداشت مشاهده"
        verbose_name_plural = "یادداشت‌های مشاهده"

    def __str__(self):
        return self.title


class ObservationTag(models.Model):
    observation = models.ForeignKey(
        Observation,
        on_delete=models.CASCADE,
        related_name="observation_tags",
        verbose_name="مشاهده بازار",
    )
    tag = models.ForeignKey(
        "market.Tag",
        on_delete=models.PROTECT,
        related_name="observation_tags",
        verbose_name="برچسب",
    )

    class Meta:
        verbose_name = "برچسب مشاهده"
        verbose_name_plural = "برچسب‌های مشاهده"

    def __str__(self):
        return f"{self.observation} - {self.tag}"
