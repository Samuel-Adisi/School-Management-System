from collections.abc import Iterable
from typing import Type

from django.db.models import Model
from django.forms import ModelForm
from django import forms

from .models import Department, Semester, AcademicSession, Subject, Programme


def create_model_form_factory(
        model_class: Type[Model],
        *,
        include_fields: Iterable[str] = None,
        exclude_fields: Iterable[str] = None
) -> Type[ModelForm]:
    class CreatedByExcludedForm(ModelForm):
        class Meta:
            model = model_class
            fields = include_fields if include_fields else '__all__'
            exclude = exclude_fields if exclude_fields else []

    return CreatedByExcludedForm


DepartmentForm = create_model_form_factory(Department, exclude_fields=['created_by',])

#SemesterForm = create_model_form_factory(Semester, exclude_fields=['created_by',])
class SemesterForm(ModelForm):
    class Meta:
        model = Semester
        fields = '__all__'
        exclude = ['created_by',]
        widgets = {
            'start_date':  forms.DateInput(attrs={'type': 'date'}),
            'end_date':  forms.DateInput(attrs={'type': 'date'}),
        }

AcademicSessionForm = create_model_form_factory(AcademicSession, exclude_fields=['created_by',])
ProgrammeForm = create_model_form_factory(Programme, exclude_fields=['created_by',])


SubjectForm = create_model_form_factory(Subject, exclude_fields=['created_by',])
