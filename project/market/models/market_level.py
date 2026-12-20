from django.db import models

from .common import BaseImage, BaseModel, BaseNote


class MarketLevel(BaseModel):
    name = models.CharField(
        max_length=255,
        verbose_name="نام مفهوم",
    )
    symbol = models.CharField(
        max_length=50,
        verbose_name="نماد اختصاری",
    )
    description = models.TextField(
        verbose_name="توضیحات",
    )

    class Meta:
        verbose_name = "ساختار بازار"
        verbose_name_plural = "ساختارهای بازار"
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} ({self.symbol})"


class ObservationMarketLevel(BaseModel):
    observation_timeframe = models.ForeignKey(
        "market.ObservationTimeframe",
        on_delete=models.CASCADE,
        related_name="market_levels",
        verbose_name="تایم‌فریم مشاهده",
    )
    market_level = models.ForeignKey(
        MarketLevel,
        on_delete=models.PROTECT,
        related_name="observations",
        verbose_name="مفهوم بازار",
    )

    class Meta:
        verbose_name = "ساختار بازار مشاهده‌شده"
        verbose_name_plural = "ساختارهای بازار مشاهده‌شده"

    def __str__(self):
        return f"{self.market_level} - {self.observation_timeframe}"


class ObservationMarketLevelImage(BaseImage):
    observation_market_level = models.ForeignKey(
        ObservationMarketLevel,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="ساختار بازار مشاهده‌شده",
    )

    class Meta:
        verbose_name = "تصویر ساختار بازار"
        verbose_name_plural = "تصاویر ساختار بازار"

    def __str__(self):
        return f"تصویر {self.observation_market_level}"


class ObservationMarketLevelNote(BaseNote):
    observation_market_level = models.ForeignKey(
        ObservationMarketLevel,
        on_delete=models.CASCADE,
        related_name="notes",
        verbose_name="ساختار بازار مشاهده‌شده",
    )

    class Meta:
        verbose_name = "یادداشت ساختار بازار"
        verbose_name_plural = "یادداشت‌های ساختار بازار"

    def __str__(self):
        return self.title