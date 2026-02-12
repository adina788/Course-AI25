from django_filters.rest_framework import FilterSet
from .models import Course, Lesson

class CourseFilter(FilterSet):
    class Meta:
        model = Course
        fields = {
            'sub_category': ['exact'],
            'level': ['exact'],
            'price': ['exact']
        }
