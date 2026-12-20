from django.urls import path

from market.views.observation import ObservationListView

app_name = "market"

urlpatterns = [
    path(
        "observations/",
        ObservationListView.as_view(),
        name="observation-list",
    ),
]