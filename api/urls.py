from django.urls import path
from . import views
from django.urls import include
from rest_framework.routers import DefaultRouter
from .views import BlogsView, CommentsView, BlogsDetailView, CommentsDetailView

router = DefaultRouter()
router.register('employees', views.EmployeeViewSet, basename='employees')
# use basename only when u r using viewsets.viewset in views.py file
# if not , thnne

urlpatterns = [

    path('students/',views.studentsView),
    path('students/<int:pk>/',views.studentDetailView),
#   path('employees/',views.Employees.as_view()),
#   path('employees/<int:pk>/',views.EmployeeDetail.as_view()),
    
    path('', include(router.urls)),    


    path('blogs/',views.BlogsView.as_view()),
    path('blogs/<int:pk>/',views.BlogsDetailView.as_view()),
    
    
    path('comments/',views.CommentsView.as_view()),
    path('comments/<int:pk>/',views.CommentsDetailView.as_view()),

    
    ]


