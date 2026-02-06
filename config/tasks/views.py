from rest_framework.viewsets import ModelViewSet
from .models import Task
from .serializers import TaskSerializer
from .permissions import IsOwner

class TaskViewSet(ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsOwner]
    filterset_fields = ['status', 'deadline']
    search_fields = ['title']
    ordering_fields = ['created_at']

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
