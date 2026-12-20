from market.models import Observation


def get_observation_list():
    """
    دریافت فهرست مشاهدات بازار.
    """
    return (
        Observation.objects
        .select_related("instrument")
        .prefetch_related("tags")
        .order_by("-observed_at")
    )


def get_observation_detail(*, observation_id):
    """
    دریافت جزئیات یک مشاهده بازار.
    """
    return (
        Observation.objects
        .select_related("instrument")
        .prefetch_related(
            "tags",
            "images",
            "notes",
            "timeframes",
            "scenarios",
            "reviews",
        )
        .filter(pk=observation_id)
        .first()
    )