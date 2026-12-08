from django.contrib import admin
from . models import Department,Employee
class EmployeeAdmin(admin.ModelAdmin):
    list_display=['id','full_name','age','email','department','role','active','salary','manager']
    list_editable=['role','active','salary','manager']
    ordering=['id']
    search_fields=['full_name','last_name']
    list_filter=['department']
admin.site.register(Department)
admin.site.register(Employee,EmployeeAdmin)



