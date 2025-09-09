from rest_framework import generics
from .models import Course
from .serializers import CourseSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Instructor
from .serializers import InstructorSerializer

class CourseListCreateView(generics.ListCreateAPIView):
    serializer_class = CourseSerializer

    def get_queryset(self):
        qs = Course.objects.all().order_by('id')
        instructor_id = self.request.query_params.get('instructor_id')
        if instructor_id:
            qs = qs.filter(instructor_id=instructor_id)
        return qs

class CourseRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer



@api_view(['GET', 'POST'])
def instructors_list_create(request):
    if request.method == 'GET':
        instructors = Instructor.objects.all().order_by('id')
        serializer = InstructorSerializer(instructors, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    # POST
    serializer = InstructorSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
