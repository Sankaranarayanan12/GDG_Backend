from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from .serializers import RegisterSerializer
from rest_framework import generics, permissions
from .models import Task
from .serializers import TaskSerializer
from django.utils import timezone
from django.db.models import Count
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
from django.db.models.functions import TruncDay, TruncWeek
from django.db.models import F, ExpressionWrapper, DurationField, Avg
import logging

logger = logging.getLogger(__name__)

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]
# List & Create
class TaskListCreateView(generics.ListCreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['status', 'priority', 'tags', 'deadline']
    search_fields = ['title', 'description']

    def get_queryset(self):
        # Only tasks of the logged-in user
        return Task.objects.filter(user=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        # Assign the logged-in user as owner
        serializer.save(user=self.request.user)
        logger.info(f"User {self.request.user.username} created task '{serializer.instance.title}' (ID: {serializer.instance.id})")

# Retrieve, Update, Delete
class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)

     # Logging for updates
    def perform_update(self, serializer):
        serializer.save()
        logger.info(f"User {self.request.user.username} updated task '{serializer.instance.title}' (ID: {serializer.instance.id})")

    # Logging for deletes
    def perform_destroy(self, instance):
        logger.info(f"User {self.request.user.username} deleted task '{instance.title}' (ID: {instance.id})")
        instance.delete()





class DashboardView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        now = timezone.now()

        total_tasks = Task.objects.filter(user=user).count()
        completed_tasks = Task.objects.filter(user=user, status='Completed').count()
        pending_tasks = Task.objects.filter(user=user).exclude(status='Completed').count()
        overdue_tasks = Task.objects.filter(
            user=user,
            deadline__lt=now
        ).exclude(status='Completed').count()

        completion_rate = (
            (completed_tasks / total_tasks) * 100
            if total_tasks > 0 else 0
        )
        daily_completed = (
    Task.objects.filter(
        user=user,
        status='Completed'
    )
    .annotate(day=TruncDay('updated_at'))
    .values('day')
    .annotate(count=Count('id'))
    .order_by('day')
)
        weekly_completed = (
    Task.objects.filter(
        user=user,
        status='Completed'
    )
    .annotate(week=TruncWeek('updated_at'))
    .values('week')
    .annotate(count=Count('id'))
    .order_by('week')
)
        avg_completion_time = Task.objects.filter(
    user=user,
    status='Completed'
).annotate(
    duration=ExpressionWrapper(
        F('updated_at') - F('created_at'),
        output_field=DurationField()
    )
).aggregate(
    avg_time=Avg('duration')
)['avg_time']
        priority_counts = Task.objects.filter(user=user).values('priority') \
                 .annotate(count=Count('priority')).order_by('-count')
        most_common_priority = priority_counts[0]['priority'] if priority_counts else "N/A"
        return Response({
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "pending_tasks": pending_tasks,
            "overdue_tasks": overdue_tasks,
            "completion_rate": round(completion_rate, 2),
            "completed_per_day": daily_completed,
            "completed_per_week": weekly_completed,
            "avg_completion_time": str(avg_completion_time) if avg_completion_time else "N/A",
            "most_common_priority": most_common_priority
        })