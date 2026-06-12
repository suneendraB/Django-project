from django.shortcuts import render,get_object_or_404
from django.http import JsonResponse
from rest_framework.response import Response
from students.models import Student
from .serializers import StudentSerializer, EmployeeSerializer
from rest_framework import status

from rest_framework.decorators import api_view
# Create your views here.

from rest_framework.views import APIView
from employees.models import Employee
from django.http import Http404

from rest_framework import mixins, generics , viewsets
from blogs.models import Blog, Comment
from blogs.serializers import BlogSerializer, CommentSerializer
from .paginations import CustomPagination


from employees.filters import EmployeeFilter


from rest_framework.filters import SearchFilter


## FUNCTION BASED VIEWS - BIT LENGTHY CODE, BUT EASY TO UNDERSTAND - 
## UNDERSTAND THIS PROPERLY 

# Function based view for API endpoint
@api_view(['GET','POST'])
def studentsView(request):
    # students = Student.objects.all() 
    # students_list = list(students.values())
    # print(students_list)
    # return JsonResponse(students_list, safe=False)


    if request.method == 'GET':
        # get all the data from students table
        students = Student.objects.all()
        # serialize the data
        serializer = StudentSerializer(students, many=True)
        # return the data as JSON response
        return Response(serializer.data,status=status.HTTP_200_OK)

    # if the request is POST, then we need to create a new student record
    elif request.method == 'POST':
        # create a new student instance
        serializer = StudentSerializer(data=request.data)
        # validate the data
        if serializer.is_valid():
            # save the data to the database
            serializer.save()
            # return the created data as JSON response
            return Response(serializer.data, status=status.HTTP_201_CREATED) 
        print(serializer.errors)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)




# Function based view for API endpoint to get a single student record by id
@api_view(['GET', 'PUT', 'DELETE'])
def studentDetailView(request, pk):
    # get the student record by id
    try:
        student = Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    # if the request is GET, then we need to return the student record
    if request.method == 'GET':
        serializer = StudentSerializer(student)
        return Response(serializer.data, status=status.HTTP_200_OK)

    # if the request is PUT, then we need to update the student record
    elif request.method == 'PUT':
        serializer = StudentSerializer(student, data=request.data)
  
        # validate the data
        if serializer.is_valid():
            # save the data to the database
            serializer.save()
            # return the updated data as JSON response
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        else: 
        # if the data is not valid, return the errors as JSON response
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


"""

# # CLASS BASED VIEWS - LESS CODE, BUT HARDER TO UNDERSTAND -
# #   UNDERSTAND THIS PROPERLY
# # Class based view for API endpoint to get all employee records and create a new employee record
# class Employees(APIView):
#     def get(self, request):
#         employees = Employee.objects.all()
#         serializer = EmployeeSerializer(employees, many = True)
#         return Response(serializer.data, status=status.HTTP_200_OK)

#     def post(self, request):
#         serializer = EmployeeSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# class EmployeeDetail(APIView):
#     def get_object(self,pk):
#         try:
#             employee = Employee.objects.get(pk=pk)
#             return employee
#         except Employee.DoesNotExist:
#             raise Http404
        

#     def get(self, request, pk):
#         employee = self.get_object(pk)
#         serializer = EmployeeSerializer(employee)
#         return Response(serializer.data, status=status.HTTP_200_OK)


#     def put(self, request, pk):
#         employee = self.get_object(pk)
#         serializer = EmployeeSerializer(employee, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_200_OK)
#         else:
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        

#     def delete(self, request, pk):
#         employee = self.get_object(pk)
#         employee.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
"""
"""
# mixins = in django rest framework, mixins are used to provide reusable functionality to class based views
# 5 built in mixins are provided by django rest framework - CreateModelMixin, ListModelMixin, RetrieveModelMixin, UpdateModelMixin, DestroyModelMixin

class Employees(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    def get(self, request):
        return self.list(request)   

    def post(self, request):
        return self.create(request)

class EmployeeDetail(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, generics.GenericAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    

    def get(self, request, pk):
        return self.retrieve(request, pk)

    def put(self, request, pk):
        return self.update(request, pk)
    
    def delete(self, request, pk):
        return self.destroy(request, pk)

"""
"""
# GENERIC VIEWS - LEAST CODE, BUT HARDEST TO UNDERSTAND -
# UNDERSTAND THIS PROPERLY    
# types of generic views - 
# ListCreateAPIView, 
# RetrieveUpdateDestroyAPIView, 
# ListAPIView, 
# CreateAPIView, 
# RetrieveAPIView, 
# UpdateAPIView, 
# DestroyAPIView    


# Generics provide a set of already mixed-in generic views that we can use to quickly create API views that perform common patterns of behavior.
class Employees(generics.ListCreateAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

# Generics
# RetrieveUpdateDestroyAPIView provides get, put, patch and delete method handlers.
class EmployeeDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    # Based on what data - u will search the employee record - 
    # In this case, we will search the employee record based on the primary key (pk)
    lookup_field = 'pk'
    

"""
"""

class EmployeeViewSet(viewsets.ViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    def list(self, request):
        employees = Employee.objects.all()
        serializer = EmployeeSerializer(employees, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def create(self,request):
        serializer = EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

     def update(self, request, pk=None):
        employee = get_object_or_404(Employee, pk=pk)
        serializer = EmployeeSerializer(employee, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def retrieve(self, request, pk=None):
        employee = get_object_or_404(Employee, pk=pk)
        serializer = EmployeeSerializer(employee)

        return Response(serializer.data, status=status.HTTP_200_OK)

"""


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    pagination_class = CustomPagination
   # filterset_fields = ['designation']
    filterset_class = EmployeeFilter
    

class BlogsView(generics.ListCreateAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    filter_backends = [SearchFilter]
    search_fields = ['blog_title']
    ordering_fields=['blog_title']


class CommentsView(generics.ListCreateAPIView):
    queryset =Comment.objects.all()
    serializer_class = CommentSerializer


class BlogsDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    # lookup_field = 'pk''

class CommentsDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    lookup_field = 'pk'
