from django.db import models


class AssetClass(models.TextChoices):
    FOREX = "FOREX", "فارکس"
    CRYPTO = "CRYPTO", "ارز دیجیتال"
    STOCKS = "STOCKS", "سهام"
    INDICES = "INDICES", "شاخص‌ها"
    COMMODITIES = "COMMODITIES", "کالاها"
    FUTURES = "FUTURES", "قراردادهای آتی"
    OTHER = "OTHER", "سایر"


class MarketSession(models.TextChoices):
    ASIAN = "ASIAN", "آسیا"
    LONDON = "LONDON", "لندن"
    NEW_YORK = "NEW_YORK", "نیویورک"
    OVERLAP = "OVERLAP", "هم‌پوشانی سشن‌ها"
    OTHER = "OTHER", "سایر"


class MarketCondition(models.TextChoices):
    TRENDING = "TRENDING", "رونددار"
    RANGING = "RANGING", "رنج"
    VOLATILE = "VOLATILE", "پرنوسان"
    CONSOLIDATING = "CONSOLIDATING", "در حال تراکم"
    UNCLEAR = "UNCLEAR", "نامشخص"


class Direction(models.TextChoices):
    BULLISH = "BULLISH", "صعودی"
    BEARISH = "BEARISH", "نزولی"
    RANGE = "RANGE", "رنج"
    UNKNOWN = "UNKNOWN", "نامشخص"


class FeatureValueType(models.TextChoices):
    NUMBER = "NUMBER", "عدد"
    BOOLEAN = "BOOLEAN", "درست یا غلط"
    CHOICE = "CHOICE", "انتخابی"
    TEXT = "TEXT", "متنی"