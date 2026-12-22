from rest_framework import generics, permissions

from .models import MyUser
from .serializers import UserSerializer

# Create your views here.
class UserCreateAPIView(generics.CreateAPIView):
    permission_classes = [permissions.AllowAny]
    serializer_class = UserSerializer
    queryset = MyUser.objects.all()