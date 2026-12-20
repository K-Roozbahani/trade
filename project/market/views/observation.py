
from django.http import Http404
from django.urls import reverse, reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from market.filters.observation import ObservationFilter
from market.forms.observation import ObservationCreateForm
from market.models import Observation
from market.selectors.observation import (
    get_observation_detail,
    get_observation_list,
)


class ObservationListView(ListView):
    """
    نمایش فهرست مشاهدات بازار همراه با فیلتر و صفحه‌بندی.
    """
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


class ObservationCreateView(CreateView):
    """
    ایجاد مشاهده جدید.
    """
    model = Observation
    form_class = ObservationCreateForm
    template_name = "market/observation/create.html"

    def get_success_url(self):
        return reverse(
            "market:observation-detail",
            kwargs={"pk": self.object.pk},
        )


class ObservationDetailView(DetailView):
    """
    نمایش جزئیات مشاهده و اطلاعات وابسته.
    """
    model = Observation
    template_name = "market/observation/detail.html"
    context_object_name = "observation"

    def get_object(self, queryset=None):
        observation = get_observation_detail(
            observation_id=self.kwargs["pk"],
        )

        if observation is None:
            raise Http404("مشاهده موردنظر پیدا نشد.")

        return observation


class ObservationUpdateView(UpdateView):
    """
    ویرایش مشاهده.
    """
    model = Observation
    form_class = ObservationCreateForm
    template_name = "market/observation/update.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["observation"] = self.object
        return context

    def get_success_url(self):
        return reverse(
            "market:observation-detail",
            kwargs={"pk": self.object.pk},
        )


class ObservationDeleteView(DeleteView):
    """
    حذف مشاهده.
    """
    model = Observation
    template_name = "market/observation/delete.html"
    context_object_name = "observation"
    success_url = reverse_lazy("market:observation-list")
