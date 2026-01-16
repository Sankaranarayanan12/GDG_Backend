
import django_filters
from .models import Task

class TaskFilter(django_filters.FilterSet):
    deadline_after = django_filters.DateTimeFilter(field_name='deadline', lookup_expr='gte')
    deadline_before = django_filters.DateTimeFilter(field_name='deadline', lookup_expr='lte')

    class Meta:
        model = Task
        fields = ['status', 'priority', 'tags', 'deadline_after', 'deadline_before']
