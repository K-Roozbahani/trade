# Observation
from .observation import (
    ObservationCreateView,
    ObservationDeleteView,
    ObservationDetailView,
    ObservationListView,
    ObservationUpdateView,
)

# Observation Timeframe
from .observation_timeframe import ObservationTimeframeCreateView

# Observation Feature
from .observation_feature import (
    ObservationFeatureCreateView,
    ObservationFeatureDeleteView,
    ObservationFeatureDetailView,
    ObservationFeatureUpdateView,
)

# Observation Market Level
from .observation_market_level import (
    ObservationMarketLevelCreateView,
    ObservationMarketLevelDeleteView,
    ObservationMarketLevelDetailView,
    ObservationMarketLevelUpdateView,
)

# Scenario
from .scenario import (
    ScenarioCreateView,
    ScenarioDeleteView,
    ScenarioDetailView,
    ScenarioUpdateView,
)

# Market Review
from .market_review import (
    MarketReviewCreateView,
    MarketReviewDeleteView,
    MarketReviewDetailView,
    MarketReviewUpdateView,
)

# Observation Image
from .observation_image import (
    ObservationImageCreateView,
    ObservationImageDeleteView,
    ObservationImageDetailView,
    ObservationImageUpdateView,
)

# Observation Note
from .observation_note import (
    ObservationNoteCreateView,
    ObservationNoteDeleteView,
    ObservationNoteDetailView,
    ObservationNoteUpdateView,
)

# Observation Timeframe Image
from .observation_timeframe_image import (
    ObservationTimeframeImageCreateView,
    ObservationTimeframeImageDeleteView,
    ObservationTimeframeImageDetailView,
    ObservationTimeframeImageUpdateView,
)

# Observation Timeframe Note
from .observation_timeframe_note import (
    ObservationTimeframeNoteCreateView,
    ObservationTimeframeNoteDeleteView,
    ObservationTimeframeNoteDetailView,
    ObservationTimeframeNoteUpdateView,
)

# Observation Feature Image
from .observation_feature_image import (
    ObservationFeatureImageCreateView,
    ObservationFeatureImageDeleteView,
    ObservationFeatureImageDetailView,
    ObservationFeatureImageUpdateView,
)

# Observation Feature Note
from .observation_feature_note import (
    ObservationFeatureNoteCreateView,
    ObservationFeatureNoteDeleteView,
    ObservationFeatureNoteDetailView,
    ObservationFeatureNoteUpdateView,
)

# Observation Market Level Image
from .observation_market_level_image import (
    ObservationMarketLevelImageCreateView,
    ObservationMarketLevelImageDeleteView,
    ObservationMarketLevelImageDetailView,
    ObservationMarketLevelImageUpdateView,
)

# Observation Market Level Note
from .observation_market_level_note import (
    ObservationMarketLevelNoteCreateView,
    ObservationMarketLevelNoteDeleteView,
    ObservationMarketLevelNoteDetailView,
    ObservationMarketLevelNoteUpdateView,
)

# Scenario Image
from .scenario_image import (
    ScenarioImageCreateView,
    ScenarioImageDeleteView,
    ScenarioImageDetailView,
    ScenarioImageUpdateView,
)

# Scenario Note
from .scenario_note import (
    ScenarioNoteCreateView,
    ScenarioNoteDeleteView,
    ScenarioNoteDetailView,
    ScenarioNoteUpdateView,
)

# Market Review Image
from .market_review_image import (
    MarketReviewImageCreateView,
    MarketReviewImageDeleteView,
    MarketReviewImageDetailView,
    MarketReviewImageUpdateView,
)

# Market Review Note
from .market_review_note import (
    MarketReviewNoteCreateView,
    MarketReviewNoteDeleteView,
    MarketReviewNoteDetailView,
    MarketReviewNoteUpdateView,
)

# Tags
from .observation_tag import ObservationTagCreateView
from .feature_definition_tag import FeatureDefinitionTagCreateView

# Feature Definition
from .feature_definition_note import FeatureDefinitionNoteCreateView
from .feature_category import FeatureCategoryCreateView
from .feature_definition import FeatureDefinitionCreateView

# Management Views
from .market_level import MarketLevelCreateView
from .timeframe import TimeframeCreateView
from .instrument import InstrumentCreateView