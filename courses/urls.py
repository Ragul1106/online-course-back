# from django.urls import path
# from .views import CourseListCreateView, CourseRetrieveUpdateDestroyView
# from .views import instructors_list_create

# urlpatterns = [
#     # Courses (CBVs)
#     path('courses/', CourseListCreateView.as_view(), name='course-list-create'),
#     path('courses/<int:pk>/', CourseRetrieveUpdateDestroyView.as_view(), name='course-detail'),
#     # Instructors (FBV)
#     path('instructors/', instructors_list_create, name='instructor-list-create'),
# ]


from django.http import HttpResponse
from django.urls import path
from .views import CourseListCreateView, CourseRetrieveUpdateDestroyView, instructors_list_create

def root_health(_request):
    return HttpResponse("Courses API running. See /courses/?instructor_id=2 and /instructors/")

urlpatterns = [
    path('', root_health, name='root'),
    path('courses/', CourseListCreateView.as_view(), name='course-list-create'),
    path('courses/<int:pk>/', CourseRetrieveUpdateDestroyView.as_view(), name='course-detail'),
    path('instructors/', instructors_list_create, name='instructor-list-create'),
]
