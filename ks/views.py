from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from django.contrib.auth.models import User
from .models import Question, Answer, Comment
from .serializers import QuestionSerializer, AnswerSerializer, CommentSerializer


class QuestionViewSet(viewsets.ModelViewSet):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializer
    permission_classes = [AllowAny]

    def perform_create(self, serializer):
        # Agar user login qilgan bo'lsa, uni author qilish
        if self.request.user.is_authenticated:
            serializer.save(author=self.request.user)
        else:
            # Agar login qilmagan bo'lsa, default user yaratish yoki None qo'yish
            try:
                default_user = User.objects.get(username='anonymous')
            except User.DoesNotExist:
                # Anonymous user yaratish
                default_user = User.objects.create_user(
                    username='anonymous',
                    email='anonymous@example.com',
                    password='anonymous123'
                )
            serializer.save(author=default_user)


class AnswerViewSet(viewsets.ModelViewSet):
    queryset = Answer.objects.all()
    serializer_class = AnswerSerializer
    permission_classes = [AllowAny]

    def perform_create(self, serializer):
        if self.request.user.is_authenticated:
            serializer.save(author=self.request.user)
        else:
            try:
                default_user = User.objects.get(username='anonymous')
            except User.DoesNotExist:
                default_user = User.objects.create_user(
                    username='anonymous',
                    email='anonymous@example.com',
                    password='anonymous123'
                )
            serializer.save(author=default_user)


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [AllowAny]

    def perform_create(self, serializer):
        if self.request.user.is_authenticated:
            serializer.save(author=self.request.user)
        else:
            try:
                default_user = User.objects.get(username='anonymous')
            except User.DoesNotExist:
                default_user = User.objects.create_user(
                    username='anonymous',
                    email='anonymous@example.com',
                    password='anonymous123'
                )
            serializer.save(author=default_user)