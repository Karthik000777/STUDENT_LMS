from django.contrib import admin
from .models import StudentDetail

# Register your models here.


class studentAdmin(admin.ModelAdmin):
    list_display=("student_name","email","course","enrolled")
    search_fields=("student_name","email","course")
    list_filter=("course",)

admin.site.register(StudentDetail,studentAdmin)    