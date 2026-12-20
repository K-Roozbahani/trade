
from django.db import models

from market.constants import MarketCondition, MarketSession
from .common import BaseImage, BaseModel, BaseNote


class Observation(BaseModel):
    instrument = models.ForeignKey(
        "market.Instrument",
        on_delete=models.PROTECT,
        related_name="observations",
        verbose_name="Instrument",
    )
    observed_at = models.DateTimeField(
        verbose_name="Observed At",
    )
    current_price = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        verbose_name="Current Price",
    )
    market_session = models.CharField(
        max_length=20,
        choices=MarketSession.choices,
        blank=True,
        null=True,
        verbose_name="Market Session",
    )
    market_condition = models.CharField(
        max_length=20,
        choices=MarketCondition.choices,
        verbose_name="Market Condition",
    )
    tags = models.ManyToManyField(
        "market.Tag",
        through="market.ObservationTag",
        related_name="observations",
        verbose_name="Tags",
    )

    class Meta:
        verbose_name = "Observation"
        verbose_name_plural = "Observations"
        ordering = ["-observed_at"]

    def __str__(self):
        return f"{self.instrument.symbol} - {self.observed_at}"


class ObservationImage(BaseImage):
    observation = models.ForeignKey(
        Observation,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="Observation",
    )

    class Meta:
        verbose_name = "Observation Image"
        verbose_name_plural = "Observation Images"

    def __str__(self):
        return f"Image - {self.observation}"


class ObservationNote(BaseNote):
    observation = models.ForeignKey(
        Observation,
        on_delete=models.CASCADE,
        related_name="notes",
        verbose_name="Observation",
    )

    class Meta:
        verbose_name = "Observation Note"
        verbose_name_plural = "Observation Notes"

    def __str__(self):
        return self.title


class ObservationTag(models.Model):
    observation = models.ForeignKey(
        Observation,
        on_delete=models.CASCADE,
        related_name="observation_tags",
        verbose_name="Observation",
    )
    tag = models.ForeignKey(
        "market.Tag",
        on_delete=models.PROTECT,
        related_name="observation_tags",
        verbose_name="Tag",
    )

    class Meta:
        verbose_name = "Observation Tag"
        verbose_name_plural = "Observation Tags"

    def __str__(self):
        return f"{self.observation} - {self.tag}"
