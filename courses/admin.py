from django.contrib import admin
from .models import Instructor, Course

@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email')
    search_fields = ('name', 'email')

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'instructor', 'total_lessons')
    list_filter = ('instructor',)
    search_fields = ('title',)
