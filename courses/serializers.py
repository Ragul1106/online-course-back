from rest_framework import serializers
from .models import Course, Instructor

class InstructorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Instructor
        fields = ['id', 'name', 'email']

class CourseSerializer(serializers.ModelSerializer):
    total_lessons = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Course
        fields = ['id', 'title', 'description', 'instructor', 'total_lessons']

    def get_total_lessons(self, obj):
        return obj.total_lessons

    def validate_title(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Course title must not be empty.")
        return value
