from model_utils.models import TimeStampedModel

from django.db import models, OperationalError
from django.conf import settings
from django.urls import reverse

from django_school_management.teachers.models import Teacher
from .constants import AcademicsURLConstants
from .utils import model_help_texts


class Department(TimeStampedModel):
    name = models.CharField(max_length=255, unique=True)
    short_name = models.CharField(
        model_help_texts.DEPARTMENT_SHORT_NAME_TEXT,
        max_length=5
    )
    code = models.PositiveIntegerField()
    contact_email = models.EmailField(
        max_length=255,
        null=True,
        blank=True
    )
    contact_phone = models.CharField(
        max_length=100,
        null=True,
        blank=True, 
    )
    short_description = models.TextField(
        help_text=model_help_texts.DEPARTMENT_SHORT_DESCRIPTION_TEXT,
        blank=True,
        null=True
    )
    department_icon = models.ImageField(
        help_text=model_help_texts.DEPARTMENT_DEPARTMENT_ICON_TEXT,
        upload_to='department_icon/',
        blank=True,
        null=True
    )
    head = models.ForeignKey(
        Teacher, on_delete=models.CASCADE,
        blank=True, null=True
    )
    
    establish_date = models.DateField(auto_now_add=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True
    )

    def dept_code(self):
        if not self.code:
            return ""
        return self.code

    def __str__(self):
        return str(self.name)
    
    def create_resource(self):
        return reverse(AcademicsURLConstants.create_department)


class AcademicSession(TimeStampedModel):
    start_year = models.PositiveIntegerField(unique=True,blank=True, null=True)
    end_year = models.PositiveIntegerField(unique=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return '{} / {}'.format(self.start_year, self.end_year)
    
    def create_resource(self):
        return reverse(AcademicsURLConstants.create_academic_session)


class Programme(TimeStampedModel):
    programme_name = models.CharField(max_length=255, unique=True, null=True, blank=True)
    DEGREE_TYPES =[          
        'BSc','Bachelor of Science',
        'HND','Higher National Diploma',
            'BTech','Bachelor of Technology',
        'BA','Bachelor of Arts',
        'BCom','Bachelor of Commerce',
        'MSc','Master of Science',
        'MA','Master of Arts',
        'MCom','Master of Commerce',
        'PhD','Doctor of Philosophy',
        'MBA','Master of Business Administration'
    
    ]

    STUDY_MODES = [
        'Full-time',
        'Part-time',
        'Online',
        'Distance Learning'
    
    ]
    programme_code = models.CharField(
        max_length=20,
        unique=True,
    )
    degree_type = models.CharField(
        max_length=50,
        choices=[(dt, dt) for dt in DEGREE_TYPES],
    )
    study_mode = models.CharField(
        max_length=20,
        choices=[(dt, dt) for dt in STUDY_MODES],
    )
    description = models.TextField(
        blank=True,
        null=True
    )
    duration_years = models.PositiveIntegerField(
        default=4
    )

    department = models.ForeignKey(Department, on_delete=models.CASCADE, blank=True, null=True)

    def __str__(self):
        return str(self.programme_name)

    def create_resource(self):
        return reverse(AcademicsURLConstants.create_programme)
    

class Subject(TimeStampedModel):
    SEMESTERS =[
        (1 , "First semester"),
        (2, "Second semester")
    ]

    LEVELS =[
        
        (100 , "level 100"),
        (200, "Level 200"),
        (300 , "Level 300"),
        (400 , "Level 400")
        

    ]
    course_title = models.CharField(max_length=50)
    course_code = models.CharField(max_length=10, unique=True)
    programme= models.ForeignKey(Programme, on_delete=models.CASCADE,
        blank=True, null=True)
    
    level = models.PositiveIntegerField(  choices= LEVELS,default=100)
    semester = models.PositiveIntegerField(choices= SEMESTERS,default=1)
    credit_hours = models.PositiveIntegerField(null=True, blank=True)
    instructor = models.ForeignKey(
        Teacher, on_delete=models.CASCADE,
        blank=True, null=True
    )
    description= models.CharField(max_length=200, null=True, blank=True)

    def __str__(self):
        return "{} ({})".format(self.course_title, self.course_code)
    
    def create_resource(self):
        return reverse(AcademicsURLConstants.create_subject)


class Batch(TimeStampedModel):
    batch_name= models.CharField(max_length=100,blank=False, null=True)
    academic_year = models.ForeignKey(AcademicSession, on_delete=models.CASCADE, blank =True)
    programme = models.ForeignKey(Programme, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    created_at =models.DateField(auto_now_add=True, blank=True, null =True)

    class Meta:
        verbose_name_plural = 'Batches'
        unique_together = ['academic_year', 'programme', 'batch_name' ,'created_at', 'is_active']
    def __str__(self):
        return f'{self.programme.programme_name} Batch ({self.academic_year})'

    def create_resource(self):
        return reverse(AcademicsURLConstants.create_batch)

class TempSerialID(TimeStampedModel):
    student = models.OneToOneField('students.Student', on_delete=models.CASCADE,
                                   related_name='student_serial')
    programme = models.ForeignKey(Programme, on_delete=models.CASCADE,
                                   related_name='temp_serials', blank=True, null=True)
    academic_year = models.ForeignKey(AcademicSession, on_delete=models.CASCADE, null=True, blank=True)
    serial = models.CharField(max_length=50, blank=True)

    # class Meta:
    #     unique_together = ['department', 'year']

    def __str__(self):
        return self.serial

    def save(self, *args, **kwargs):
        if self.student.admission_student.admitted:
            super().save(*args, **kwargs)
        else:
            raise OperationalError('Please check if student is admitted or not.')

    def get_serial(self):
        # Get current year last two digit
        yf = str(self.student.ac_session)[-2:]
        # Get current batch of student's department
        bn = self.student.batch.number
        # Get department code
        dc = self.department.code
        # Get admission serial of student by department
        syl = self.serial

        # return something like: 21-15-666-15
        return f'{yf}-{bn}-{dc}-{syl}'

      

from datetime import date
from django.utils import timezone
class Semester(TimeStampedModel):
    SEMESTERS =[
        (1 , "First semester"),
        (2, "Second semester")
    ]
    semester_number = models.IntegerField(choices=SEMESTERS , default='')
    batch= models.ForeignKey(Batch, on_delete=models.CASCADE, default='')
    start_date = models.DateField(blank =True)
    end_date = models.DateField(blank=True)
    
    is_active = models.BooleanField(default=True)
    class Meta:
        ordering = ['semester_number', ]

    def __str__(self):
        if self.semester_number == 1:
            return '1st'
        if self.semester_number == 2:
            return '2nd'
        if self.semester_number and 3 < self.semester_number <= 12:
            return '%sth' % self.semester_number
    
    def create_resource(self):
        return reverse(AcademicsURLConstants.create_semester)