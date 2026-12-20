
from django.db import models

from .common import BaseImage, BaseModel, BaseNote


class MarketLevel(BaseModel):
    name = models.CharField(
        max_length=255,
        verbose_name="Name",
    )
    symbol = models.CharField(
        max_length=50,
        verbose_name="Symbol",
    )
    description = models.TextField(
        verbose_name="Description",
    )

    class Meta:
        verbose_name = "Market Level"
        verbose_name_plural = "Market Levels"
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} ({self.symbol})"


class ObservationMarketLevel(BaseModel):
    observation_timeframe = models.ForeignKey(
        "market.ObservationTimeframe",
        on_delete=models.CASCADE,
        related_name="market_levels",
        verbose_name="Observation Timeframe",
    )
    market_level = models.ForeignKey(
        MarketLevel,
        on_delete=models.PROTECT,
        related_name="observations",
        verbose_name="Market Level",
    )

    class Meta:
        verbose_name = "Observation Market Level"
        verbose_name_plural = "Observation Market Levels"

    def __str__(self):
        return f"{self.market_level} - {self.observation_timeframe}"


class ObservationMarketLevelImage(BaseImage):
    observation_market_level = models.ForeignKey(
        ObservationMarketLevel,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="Observation Market Level",
    )

    class Meta:
        verbose_name = "Observation Market Level Image"
        verbose_name_plural = "Observation Market Level Images"

    def __str__(self):
        return f"Image - {self.observation_market_level}"


class ObservationMarketLevelNote(BaseNote):
    observation_market_level = models.ForeignKey(
        ObservationMarketLevel,
        on_delete=models.CASCADE,
        related_name="notes",
        verbose_name="Observation Market Level",
    )

    class Meta:
        verbose_name = "Observation Market Level Note"
        verbose_name_plural = "Observation Market Level Notes"

    def __str__(self):
        return self.title
