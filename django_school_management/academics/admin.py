from django.contrib import admin
from .models import (AcademicSession,
                     Semester, Department,
                     Batch, TempSerialID,
                     Subject,Programme)


class AcademicSessionAdmin(admin.ModelAdmin):
    list_display = ('start_year', 'end_year', 'created_by')


class BatchAdmin(admin.ModelAdmin):
    list_display = ('academic_year','programme',)


class TempSerialIDAdmin(admin.ModelAdmin):
    list_display = ('academic_year', 'serial', 'programme', 'student')

admin.site.register(AcademicSession, AcademicSessionAdmin)
admin.site.register(Batch, BatchAdmin)
admin.site.register(TempSerialID, TempSerialIDAdmin)
admin.site.register(Semester)
admin.site.register(Department)
admin.site.register(Subject)
admin.site.register(Programme)