
from django.contrib import admin

from market.models import (
    FeatureCategory,
    FeatureDefinition,
    FeatureDefinitionNote,
    FeatureDefinitionTag,
    Instrument,
    MarketLevel,
    MarketReview,
    MarketReviewImage,
    MarketReviewNote,
    Observation,
    ObservationFeature,
    ObservationFeatureImage,
    ObservationFeatureNote,
    ObservationImage,
    ObservationMarketLevel,
    ObservationMarketLevelImage,
    ObservationMarketLevelNote,
    ObservationNote,
    ObservationTag,
    ObservationTimeframe,
    ObservationTimeframeImage,
    ObservationTimeframeNote,
    Scenario,
    ScenarioImage,
    ScenarioNote,
    Tag,
    Timeframe,
)


@admin.register(Instrument)
class InstrumentAdmin(admin.ModelAdmin):
    list_display = (
        "symbol",
        "name",
        "asset_class",
        "market",
        "is_active",
    )
    list_filter = ("asset_class", "market", "is_active")
    search_fields = ("symbol", "name")
    ordering = ("symbol",)


@admin.register(Observation)
class ObservationAdmin(admin.ModelAdmin):
    list_display = (
        "instrument",
        "observed_at",
        "current_price",
        "market_session",
        "market_condition",
        "is_active",
    )
    list_filter = (
        "market_session",
        "market_condition",
        "is_active",
    )
    search_fields = (
        "instrument__symbol",
        "instrument__name",
        "notes__title",
        "notes__content",
    )
    date_hierarchy = "observed_at"
    autocomplete_fields = ("instrument",)
    ordering = ("-observed_at",)


@admin.register(ObservationTimeframe)
class ObservationTimeframeAdmin(admin.ModelAdmin):
    list_display = (
        "observation",
        "timeframe",
        "direction",
        "is_active",
    )
    list_filter = ("timeframe", "direction", "is_active")
    search_fields = (
        "observation__instrument__symbol",
        "timeframe",
    )
    autocomplete_fields = (
        "observation",
        "timeframe",
    )


@admin.register(FeatureCategory)
class FeatureCategoryAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "slug",
        "ordering",
        "is_active",
    )
    list_filter = ("is_active",)
    search_fields = ("name", "slug")
    ordering = ("ordering", "name")


@admin.register(FeatureDefinition)
class FeatureDefinitionAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "category",
        "value_type",
        "is_filterable",
        "is_active",
    )
    list_filter = (
        "category",
        "value_type",
        "is_filterable",
        "is_active",
    )
    search_fields = (
        "name",
        "slug",
        "category__name",
    )
    autocomplete_fields = ("category",)
    ordering = ("category", "name")


@admin.register(ObservationFeature)
class ObservationFeatureAdmin(admin.ModelAdmin):
    list_display = (
        "observation_timeframe",
        "feature",
        "value_number",
        "value_boolean",
        "value_choice",
        "is_active",
    )
    list_filter = (
        "feature__category",
        "feature",
        "is_active",
    )
    search_fields = (
        "observation_timeframe__observation__instrument__symbol",
        "feature__name",
    )
    autocomplete_fields = (
        "observation_timeframe",
        "feature",
    )


@admin.register(MarketLevel)
class MarketLevelAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "symbol",
        "is_active",
    )
    list_filter = ("is_active",)
    search_fields = ("name", "symbol")
    ordering = ("name",)


@admin.register(ObservationMarketLevel)
class ObservationMarketLevelAdmin(admin.ModelAdmin):
    list_display = (
        "observation_timeframe",
        "market_level",
        "is_active",
    )
    list_filter = ("market_level", "is_active")
    search_fields = (
        "observation_timeframe__observation__instrument__symbol",
        "market_level__name",
        "market_level__symbol",
    )
    autocomplete_fields = (
        "observation_timeframe",
        "market_level",
    )


@admin.register(Scenario)
class ScenarioAdmin(admin.ModelAdmin):
    list_display = (
        "observation",
        "direction",
        "price",
        "stop_loss",
        "take_profit",
        "risk_reward",
        "result",
        "real",
        "start_time",
        "is_active",
    )
    list_filter = (
        "direction",
        "result",
        "real",
        "is_active",
    )
    search_fields = ("observation__instrument__symbol",)
    date_hierarchy = "start_time"
    autocomplete_fields = ("observation",)
    ordering = ("-start_time",)


@admin.register(MarketReview)
class MarketReviewAdmin(admin.ModelAdmin):
    list_display = (
        "observation",
        "observation_timeframe",
        "reviewed_at",
        "start_price",
        "end_price",
        "actual_direction",
        "is_active",
    )
    list_filter = (
        "actual_direction",
        "is_active",
    )
    search_fields = ("observation__instrument__symbol",)
    date_hierarchy = "reviewed_at"
    autocomplete_fields = (
        "observation",
        "observation_timeframe",
    )


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "slug",
        "color",
        "is_active",
    )
    list_filter = ("is_active",)
    search_fields = ("name", "slug")
    ordering = ("name",)


# --------------------------------------------------
# Observation Images and Notes
# --------------------------------------------------

@admin.register(ObservationImage)
class ObservationImageAdmin(admin.ModelAdmin):
    list_display = ("observation", "created_at")
    search_fields = ("observation__instrument__symbol",)
    autocomplete_fields = ("observation",)


@admin.register(ObservationNote)
class ObservationNoteAdmin(admin.ModelAdmin):
    list_display = ("title", "observation", "created_at", "updated_at")
    search_fields = (
        "title",
        "content",
        "observation__instrument__symbol",
    )
    autocomplete_fields = ("observation",)


@admin.register(ObservationTag)
class ObservationTagAdmin(admin.ModelAdmin):
    list_display = ("observation", "tag")
    search_fields = (
        "observation__instrument__symbol",
        "tag__name",
    )
    autocomplete_fields = ("observation", "tag")


# --------------------------------------------------
# Observation Timeframe Images and Notes
# --------------------------------------------------

@admin.register(ObservationTimeframeImage)
class ObservationTimeframeImageAdmin(admin.ModelAdmin):
    list_display = ("observation_timeframe", "created_at")
    search_fields = (
        "observation_timeframe__observation__instrument__symbol",
        "observation_timeframe__timeframe",
    )
    autocomplete_fields = ("observation_timeframe",)


@admin.register(ObservationTimeframeNote)
class ObservationTimeframeNoteAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "observation_timeframe",
        "created_at",
        "updated_at",
    )
    search_fields = (
        "title",
        "content",
        "observation_timeframe__observation__instrument__symbol",
    )
    autocomplete_fields = ("observation_timeframe",)


# --------------------------------------------------
# Feature Images, Notes and Tags
# --------------------------------------------------

@admin.register(FeatureDefinitionNote)
class FeatureDefinitionNoteAdmin(admin.ModelAdmin):
    list_display = ("title", "feature_definition", "created_at")
    search_fields = (
        "title",
        "content",
        "feature_definition__name",
    )
    autocomplete_fields = ("feature_definition",)


@admin.register(FeatureDefinitionTag)
class FeatureDefinitionTagAdmin(admin.ModelAdmin):
    list_display = ("feature_definition", "tag")
    search_fields = (
        "feature_definition__name",
        "tag__name",
    )
    autocomplete_fields = ("feature_definition", "tag")


@admin.register(ObservationFeatureImage)
class ObservationFeatureImageAdmin(admin.ModelAdmin):
    list_display = ("observation_feature", "created_at")
    search_fields = (
        "observation_feature__feature__name",
        "observation_feature__observation_timeframe__observation__instrument__symbol",
    )
    autocomplete_fields = ("observation_feature",)


@admin.register(ObservationFeatureNote)
class ObservationFeatureNoteAdmin(admin.ModelAdmin):
    list_display = ("title", "observation_feature", "created_at")
    search_fields = (
        "title",
        "content",
        "observation_feature__feature__name",
    )
    autocomplete_fields = ("observation_feature",)


# --------------------------------------------------
# Market Level Images and Notes
# --------------------------------------------------

@admin.register(ObservationMarketLevelImage)
class ObservationMarketLevelImageAdmin(admin.ModelAdmin):
    list_display = ("observation_market_level", "created_at")
    search_fields = (
        "observation_market_level__market_level__name",
        "observation_market_level__observation_timeframe__observation__instrument__symbol",
    )
    autocomplete_fields = ("observation_market_level",)


@admin.register(ObservationMarketLevelNote)
class ObservationMarketLevelNoteAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "observation_market_level",
        "created_at",
    )
    search_fields = (
        "title",
        "content",
        "observation_market_level__market_level__name",
    )
    autocomplete_fields = ("observation_market_level",)


# --------------------------------------------------
# Scenario Images and Notes
# --------------------------------------------------

@admin.register(ScenarioImage)
class ScenarioImageAdmin(admin.ModelAdmin):
    list_display = ("scenario", "created_at")
    search_fields = ("scenario__observation__instrument__symbol",)
    autocomplete_fields = ("scenario",)


@admin.register(ScenarioNote)
class ScenarioNoteAdmin(admin.ModelAdmin):
    list_display = ("title", "scenario", "created_at")
    search_fields = (
        "title",
        "content",
        "scenario__observation__instrument__symbol",
    )
    autocomplete_fields = ("scenario",)


# --------------------------------------------------
# Market Review Images and Notes
# --------------------------------------------------

@admin.register(MarketReviewImage)
class MarketReviewImageAdmin(admin.ModelAdmin):
    list_display = ("market_review", "created_at")
    search_fields = (
        "market_review__observation__instrument__symbol",
    )
    autocomplete_fields = ("market_review",)


@admin.register(MarketReviewNote)
class MarketReviewNoteAdmin(admin.ModelAdmin):
    list_display = ("title", "market_review", "created_at")
    search_fields = (
        "title",
        "content",
        "market_review__observation__instrument__symbol",
    )
    autocomplete_fields = ("market_review",)

@admin.register(Timeframe)
class TimeframeAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "code",
        "is_active",
        "created_at",
    )
    list_filter = (
        "is_active",
    )
    search_fields = (
        "name",
        "code",
    )
    ordering = (
        "name",
    )