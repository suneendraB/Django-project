import django_filters
from .models import Employee


class EmployeeFilter(django_filters.FilterSet):
    designation = django_filters.CharFilter(field_name='designation',lookup_expr='iexact') 
    emp_name = django_filters.CharFilter(field_name= 'employee_name',lookup_expr = 'icontains')
   # id = django_filters.RangeFilter(field_name='id')
    id_min = django_filters.CharFilter(method='filter_by_id_range',label='FROM EmployeeID')
    id_max = django_filters.CharFilter(method='filter_by_id_range',label='TO EmployeeID')

    class Meta:
        model = Employee
        # fields = ['designation','id']
        fields = ['designation','employee_name','id_min', 'id_max']

    def filter_by_id_range(self,queryset, name, value):
        if name == 'id_min':
            return queryset.filter(employee_id__gte=value)      
        elif name == 'id_max':
            return queryset.filter(employee_id__lte=value)

        return queryset

