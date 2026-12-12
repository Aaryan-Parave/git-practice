from django.urls import path

from .views import (
    StudentDetailView,
    StudentListView,
    student_create,
)

urlpatterns = [
    path(
        'add/',
        student_create,
        name='student_add',
    ),
    path(
        '',
        StudentListView.as_view(),
        name='student_list',
    ),
    path(
        '<int:pk>/',
        StudentDetailView.as_view(),
        name='student_detail',
    ),
]
