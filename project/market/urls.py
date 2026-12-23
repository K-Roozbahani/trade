
from django.urls import path

from market.views.observation import (
    ObservationCreateView,
    ObservationDeleteView,
    ObservationDetailView,
    ObservationListView,
    ObservationUpdateView,
)
from market.views.observation_timeframe import ObservationTimeframeCreateView
from market.views.observation_feature import ObservationFeatureCreateView
from market.views.observation_market_level import ObservationMarketLevelCreateView
from market.views.scenario import ScenarioCreateView
from market.views.market_review import MarketReviewCreateView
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
from market.views.feature_category import FeatureCategoryCreateView
from market.views.feature_definition import FeatureDefinitionCreateView
from market.views.market_level import MarketLevelCreateView
from market.views.timeframe import TimeframeCreateView
from market.views.instrument import InstrumentCreateView


app_name = "market"

urlpatterns = [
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
    path(
        "observations/<int:observation_id>/timeframes/create/",
        ObservationTimeframeCreateView.as_view(),
        name="observation-timeframe-create",
    ),
    path(
        "observations/<int:observation_id>/timeframes/<int:timeframe_id>/features/create/",
        ObservationFeatureCreateView.as_view(),
        name="observation-feature-create",
    ),
    path(
        "observations/<int:observation_id>/timeframes/<int:timeframe_id>/market-levels/create/",
        ObservationMarketLevelCreateView.as_view(),
        name="observation-market-level-create",
    ),
    path(
        "observations/<int:observation_id>/scenarios/create/",
        ScenarioCreateView.as_view(),
        name="scenario-create",
    ),
    path(
        "observations/<int:observation_id>/reviews/create/",
        MarketReviewCreateView.as_view(),
        name="market-review-create",
    ),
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
    path(
        "observations/<int:observation_id>/timeframes/<int:timeframe_id>/images/create/",
        ObservationTimeframeImageCreateView.as_view(),
        name="observation-timeframe-image-create",
    ),
    path(
        "observations/<int:observation_id>/timeframes/<int:timeframe_id>/notes/create/",
        ObservationTimeframeNoteCreateView.as_view(),
        name="observation-timeframe-note-create",
    ),path(
        "observations/<int:observation_id>/timeframes/<int:timeframe_id>/features/<int:feature_id>/images/create/",
        ObservationFeatureImageCreateView.as_view(),
        name="observation-feature-image-create",
    ),
    path(
        "observations/<int:observation_id>/timeframes/<int:timeframe_id>/features/<int:feature_id>/notes/create/",
        ObservationFeatureNoteCreateView.as_view(),
        name="observation-feature-note-create",
    ),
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
    path(
        "observations/<int:observation_id>/tags/create/",
        ObservationTagCreateView.as_view(),
        name="observation-tag-create",
    ),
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
    path(
        "feature-categories/create/",
        FeatureCategoryCreateView.as_view(),
        name="feature-category-create",
    ),
    path(
        "feature-definitions/create/",
        FeatureDefinitionCreateView.as_view(),
        name="feature-definition-create",
    ),
    path(
        "market-levels/create/",
        MarketLevelCreateView.as_view(),
        name="market-level-create",
    ),
    path(
        "timeframes/create/",
        TimeframeCreateView.as_view(),
        name="timeframe-create",
    ),
    path(
        "instruments/create/",
        InstrumentCreateView.as_view(),
        name="instrument-create",
    ),
]
