
from django.urls import path

from market.views.observation import (
    ObservationCreateView,
    ObservationDeleteView,
    ObservationDetailView,
    ObservationListView,
    ObservationUpdateView,
)
from market.views.observation_timeframe import (
    ObservationTimeframeCreateView,
    ObservationTimeframeDeleteView,
    ObservationTimeframeUpdateView,
)
from market.views.observation_feature import (
    ObservationFeatureCreateView,
    ObservationFeatureDeleteView,
    ObservationFeatureDetailView,
    ObservationFeatureUpdateView,
)
from market.views.observation_market_level import (
    ObservationMarketLevelCreateView,
    ObservationMarketLevelDeleteView,
    ObservationMarketLevelDetailView,
    ObservationMarketLevelUpdateView,
)
from market.views.scenario import (
    ScenarioCreateView,
    ScenarioDeleteView,
    ScenarioDetailView,
    ScenarioUpdateView,
)
from market.views.market_review import (
    MarketReviewCreateView,
    MarketReviewDeleteView,
    MarketReviewDetailView,
    MarketReviewUpdateView,
)
from market.views.observation_image import ObservationImageCreateView
from market.views.observation_note import ObservationNoteCreateView
from market.views.observation_timeframe_image import (
    ObservationTimeframeImageCreateView,
)
from market.views.observation_timeframe_note import (
    ObservationTimeframeNoteCreateView,
)
from market.views.observation_feature_image import (
    ObservationFeatureImageCreateView,
)
from market.views.observation_feature_note import (
    ObservationFeatureNoteCreateView,
)
from market.views.observation_market_level_image import (
    ObservationMarketLevelImageCreateView,
)
from market.views.observation_market_level_note import (
    ObservationMarketLevelNoteCreateView,
)
from market.views.scenario_image import ScenarioImageCreateView
from market.views.scenario_note import ScenarioNoteCreateView
from market.views.market_review_image import MarketReviewImageCreateView
from market.views.market_review_note import MarketReviewNoteCreateView
from market.views.observation_tag import ObservationTagCreateView
from market.views.feature_definition_tag import (
    FeatureDefinitionTagCreateView,
)
from market.views.feature_definition_note import (
    FeatureDefinitionNoteCreateView,
)
from market.views.feature_category import (
    FeatureCategoryCreateView,
    FeatureCategoryDeleteView,
    FeatureCategoryDetailView,
    FeatureCategoryListView,
    FeatureCategoryUpdateView,
)
from market.views.feature_definition import (
    FeatureDefinitionCreateView,
    FeatureDefinitionDeleteView,
    FeatureDefinitionDetailView,
    FeatureDefinitionListView,
    FeatureDefinitionUpdateView,
)
from market.views.market_level import (
    MarketLevelCreateView,
    MarketLevelDeleteView,
    MarketLevelDetailView,
    MarketLevelListView,
    MarketLevelUpdateView,
)
from market.views.timeframe import (
    TimeframeCreateView,
    TimeframeDeleteView,
    TimeframeDetailView,
    TimeframeListView,
    TimeframeUpdateView,
)
from market.views.instrument import (
    InstrumentCreateView,
    InstrumentDeleteView,
    InstrumentDetailView,
    InstrumentListView,
    InstrumentUpdateView,
)
from market.views.tag import (
    TagCreateView,
    TagDeleteView,
    TagDetailView,
    TagListView,
    TagUpdateView,
)


app_name = "market"


urlpatterns = [
    # Observations
    path(
        "observations/",
        ObservationListView.as_view(),
        name="observation-list",
    ),
    path(
        "observations/create/",
        ObservationCreateView.as_view(),
        name="observation-create",
    ),
    path(
        "observations/<int:pk>/",
        ObservationDetailView.as_view(),
        name="observation-detail",
    ),
    path(
        "observations/<int:pk>/update/",
        ObservationUpdateView.as_view(),
        name="observation-update",
    ),
    path(
        "observations/<int:pk>/delete/",
        ObservationDeleteView.as_view(),
        name="observation-delete",
    ),

    # Observation Timeframes
    path(
        "observations/<int:observation_id>/timeframes/create/",
        ObservationTimeframeCreateView.as_view(),
        name="observation-timeframe-create",
    ),
    path(
        "observations/<int:observation_id>/timeframes/<int:pk>/update/",
        ObservationTimeframeUpdateView.as_view(),
        name="observation-timeframe-update",
    ),
    path(
        "observations/<int:observation_id>/timeframes/<int:pk>/delete/",
        ObservationTimeframeDeleteView.as_view(),
        name="observation-timeframe-delete",
    ),

    # Observation Features
    path(
        "observations/<int:observation_id>/timeframes/<int:timeframe_id>/features/create/",
        ObservationFeatureCreateView.as_view(),
        name="observation-feature-create",
    ),
    path(
        "observations/<int:observation_id>/timeframes/<int:timeframe_id>/features/<int:pk>/",
        ObservationFeatureDetailView.as_view(),
        name="observation-feature-detail",
    ),
    path(
        "observations/<int:observation_id>/timeframes/<int:timeframe_id>/features/<int:pk>/update/",
        ObservationFeatureUpdateView.as_view(),
        name="observation-feature-update",
    ),
    path(
        "observations/<int:observation_id>/timeframes/<int:timeframe_id>/features/<int:pk>/delete/",
        ObservationFeatureDeleteView.as_view(),
        name="observation-feature-delete",
    ),

    # Observation Market Levels
    path(
        "observations/<int:observation_id>/timeframes/<int:timeframe_id>/market-levels/create/",
        ObservationMarketLevelCreateView.as_view(),
        name="observation-market-level-create",
    ),
    path(
        "observations/<int:observation_id>/timeframes/<int:timeframe_id>/market-levels/<int:pk>/",
        ObservationMarketLevelDetailView.as_view(),
        name="observation-market-level-detail",
    ),
    path(
        "observations/<int:observation_id>/timeframes/<int:timeframe_id>/market-levels/<int:pk>/update/",
        ObservationMarketLevelUpdateView.as_view(),
        name="observation-market-level-update",
    ),
    path(
        "observations/<int:observation_id>/timeframes/<int:timeframe_id>/market-levels/<int:pk>/delete/",
        ObservationMarketLevelDeleteView.as_view(),
        name="observation-market-level-delete",
    ),

    # Scenarios
    path(
        "observations/<int:observation_id>/scenarios/create/",
        ScenarioCreateView.as_view(),
        name="scenario-create",
    ),
    path(
        "observations/<int:observation_id>/scenarios/<int:pk>/",
        ScenarioDetailView.as_view(),
        name="scenario-detail",
    ),
    path(
        "observations/<int:observation_id>/scenarios/<int:pk>/update/",
        ScenarioUpdateView.as_view(),
        name="scenario-update",
    ),
    path(
        "observations/<int:observation_id>/scenarios/<int:pk>/delete/",
        ScenarioDeleteView.as_view(),
        name="scenario-delete",
    ),

    # Market Reviews
    path(
        "observations/<int:observation_id>/reviews/create/",
        MarketReviewCreateView.as_view(),
        name="market-review-create",
    ),
    path(
        "observations/<int:observation_id>/reviews/<int:pk>/",
        MarketReviewDetailView.as_view(),
        name="market-review-detail",
    ),
    path(
        "observations/<int:observation_id>/reviews/<int:pk>/update/",
        MarketReviewUpdateView.as_view(),
        name="market-review-update",
    ),
    path(
        "observations/<int:observation_id>/reviews/<int:pk>/delete/",
        MarketReviewDeleteView.as_view(),
        name="market-review-delete",
    ),

    # Observation Images and Notes
    path(
        "observations/<int:observation_id>/images/create/",
        ObservationImageCreateView.as_view(),
        name="observation-image-create",
    ),
    path(
        "observations/<int:observation_id>/notes/create/",
        ObservationNoteCreateView.as_view(),
        name="observation-note-create",
    ),

    # Timeframe Images and Notes
    path(
        "observations/<int:observation_id>/timeframes/<int:timeframe_id>/images/create/",
        ObservationTimeframeImageCreateView.as_view(),
        name="observation-timeframe-image-create",
    ),
    path(
        "observations/<int:observation_id>/timeframes/<int:timeframe_id>/notes/create/",
        ObservationTimeframeNoteCreateView.as_view(),
        name="observation-timeframe-note-create",
    ),

    # Feature Images and Notes
    path(
        "observations/<int:observation_id>/timeframes/<int:timeframe_id>/features/<int:feature_id>/images/create/",
        ObservationFeatureImageCreateView.as_view(),
        name="observation-feature-image-create",
    ),
    path(
        "observations/<int:observation_id>/timeframes/<int:timeframe_id>/features/<int:feature_id>/notes/create/",
        ObservationFeatureNoteCreateView.as_view(),
        name="observation-feature-note-create",
    ),

    # Market Level Images and Notes
    path(
        "observations/<int:observation_id>/timeframes/<int:timeframe_id>/market-levels/<int:market_level_id>/images/create/",
        ObservationMarketLevelImageCreateView.as_view(),
        name="observation-market-level-image-create",
    ),
    path(
        "observations/<int:observation_id>/timeframes/<int:timeframe_id>/market-levels/<int:market_level_id>/notes/create/",
        ObservationMarketLevelNoteCreateView.as_view(),
        name="observation-market-level-note-create",
    ),

    # Scenario Images and Notes
    path(
        "observations/<int:observation_id>/scenarios/<int:scenario_id>/images/create/",
        ScenarioImageCreateView.as_view(),
        name="scenario-image-create",
    ),
    path(
        "observations/<int:observation_id>/scenarios/<int:scenario_id>/notes/create/",
        ScenarioNoteCreateView.as_view(),
        name="scenario-note-create",
    ),

    # Review Images and Notes
    path(
        "observations/<int:observation_id>/reviews/<int:review_id>/images/create/",
        MarketReviewImageCreateView.as_view(),
        name="market-review-image-create",
    ),
    path(
        "observations/<int:observation_id>/reviews/<int:review_id>/notes/create/",
        MarketReviewNoteCreateView.as_view(),
        name="market-review-note-create",
    ),

    # Observation Tags
    path(
        "observations/<int:observation_id>/tags/create/",
        ObservationTagCreateView.as_view(),
        name="observation-tag-create",
    ),

    # Feature Definition Tags and Notes
    path(
        "feature-definitions/<int:feature_definition_id>/tags/create/",
        FeatureDefinitionTagCreateView.as_view(),
        name="feature-definition-tag-create",
    ),
    path(
        "feature-definitions/<int:feature_definition_id>/notes/create/",
        FeatureDefinitionNoteCreateView.as_view(),
        name="feature-definition-note-create",
    ),

    # Feature Categories
    path(
        "feature-categories/",
        FeatureCategoryListView.as_view(),
        name="feature-category-list",
    ),
    path(
        "feature-categories/create/",
        FeatureCategoryCreateView.as_view(),
        name="feature-category-create",
    ),
    path(
        "feature-categories/<int:pk>/",
        FeatureCategoryDetailView.as_view(),
        name="feature-category-detail",
    ),
    path(
        "feature-categories/<int:pk>/update/",
        FeatureCategoryUpdateView.as_view(),
        name="feature-category-update",
    ),
    path(
        "feature-categories/<int:pk>/delete/",
        FeatureCategoryDeleteView.as_view(),
        name="feature-category-delete",
    ),

    # Feature Definitions
    path(
        "feature-definitions/",
        FeatureDefinitionListView.as_view(),
        name="feature-definition-list",
    ),
    path(
        "feature-definitions/create/",
        FeatureDefinitionCreateView.as_view(),
        name="feature-definition-create",
    ),
    path(
        "feature-definitions/<int:pk>/",
        FeatureDefinitionDetailView.as_view(),
        name="feature-definition-detail",
    ),
    path(
        "feature-definitions/<int:pk>/update/",
        FeatureDefinitionUpdateView.as_view(),
        name="feature-definition-update",
    ),
    path(
        "feature-definitions/<int:pk>/delete/",
        FeatureDefinitionDeleteView.as_view(),
        name="feature-definition-delete",
    ),

    # Market Levels
    path(
        "market-levels/",
        MarketLevelListView.as_view(),
        name="market-level-list",
    ),
    path(
        "market-levels/create/",
        MarketLevelCreateView.as_view(),
        name="market-level-create",
    ),
    path(
        "market-levels/<int:pk>/",
        MarketLevelDetailView.as_view(),
        name="market-level-detail",
    ),
    path(
        "market-levels/<int:pk>/update/",
        MarketLevelUpdateView.as_view(),
        name="market-level-update",
    ),
    path(
        "market-levels/<int:pk>/delete/",
        MarketLevelDeleteView.as_view(),
        name="market-level-delete",
    ),

    # Timeframes
    path(
        "timeframes/",
        TimeframeListView.as_view(),
        name="timeframe-list",
    ),
    path(
        "timeframes/create/",
        TimeframeCreateView.as_view(),
        name="timeframe-create",
    ),
    path(
        "timeframes/<int:pk>/",
        TimeframeDetailView.as_view(),
        name="timeframe-detail",
    ),
    path(
        "timeframes/<int:pk>/update/",
        TimeframeUpdateView.as_view(),
        name="timeframe-update",
    ),
    path(
        "timeframes/<int:pk>/delete/",
        TimeframeDeleteView.as_view(),
        name="timeframe-delete",
    ),

    # Instruments
    path(
        "instruments/",
        InstrumentListView.as_view(),
        name="instrument-list",
    ),
    path(
        "instruments/create/",
        InstrumentCreateView.as_view(),
        name="instrument-create",
    ),
    path(
        "instruments/<int:pk>/",
        InstrumentDetailView.as_view(),
        name="instrument-detail",
    ),
    path(
        "instruments/<int:pk>/update/",
        InstrumentUpdateView.as_view(),
        name="instrument-update",
    ),
    path(
        "instruments/<int:pk>/delete/",
        InstrumentDeleteView.as_view(),
        name="instrument-delete",
    ),

    # Tags
    path(
        "tags/",
        TagListView.as_view(),
        name="tag-list",
    ),
    path(
        "tags/create/",
        TagCreateView.as_view(),
        name="tag-create",
    ),
    path(
        "tags/<int:pk>/",
        TagDetailView.as_view(),
        name="tag-detail",
    ),
    path(
        "tags/<int:pk>/update/",
        TagUpdateView.as_view(),
        name="tag-update",
    ),
    path(
        "tags/<int:pk>/delete/",
        TagDeleteView.as_view(),
        name="tag-delete",
    ),
]
