
import django_filters
from django.db.models import Q

from market.models import Observation


class ObservationFilter(django_filters.FilterSet):
    instrument = django_filters.NumberFilter(
        field_name="instrument_id",
        label="نماد معاملاتی",
    )

    market_session = django_filters.ChoiceFilter(
        field_name="market_session",
        choices=Observation._meta.get_field("market_session").choices,
        label="سشن بازار",
    )

    market_condition = django_filters.ChoiceFilter(
        field_name="market_condition",
        choices=Observation._meta.get_field("market_condition").choices,
        label="وضعیت بازار",
    )

    tag = django_filters.NumberFilter(
        field_name="tags__id",
        label="برچسب",
        distinct=True,
    )

    date_from = django_filters.DateFilter(
        field_name="observed_at",
        lookup_expr="date__gte",
        label="از تاریخ",
    )

    date_to = django_filters.DateFilter(
        field_name="observed_at",
        lookup_expr="date__lte",
        label="تا تاریخ",
    )

    search = django_filters.CharFilter(
        method="filter_search",
        label="جست‌وجو",
    )

    class Meta:
        model = Observation
        fields = []

    def filter_search(self, queryset, name, value):
        return queryset.filter(
            Q(instrument__symbol__icontains=value)
            | Q(instrument__name__icontains=value)
            | Q(notes__title__icontains=value)
            | Q(notes__content__icontains=value)
        ).distinct()
