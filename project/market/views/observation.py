
from django.views.generic import ListView

from market.filters.observation import ObservationFilter
from market.selectors.observation import get_observation_list


class ObservationListView(ListView):
    template_name = "market/observation/list.html"
    context_object_name = "observations"
    paginate_by = 20

    def get_queryset(self):
        queryset = get_observation_list()

        self.filter = ObservationFilter(
            self.request.GET,
            queryset=queryset,
        )

        return self.filter.qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["filter"] = self.filter

        return context
