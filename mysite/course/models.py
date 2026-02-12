from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField
from rest_framework.fields import URLField

USER_ROLE = (
    ('STUDENT', 'STUDENT'),
    ('TEACHER', 'TEACHER')
    )

class User(AbstractUser):
    pass

class Student(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='student')
    phone_number = PhoneNumberField(region='KG', default='+996')
    full_name = models.CharField(max_length=50)
    age = models.PositiveSmallIntegerField(default=0)
    user_role = models.CharField(max_length=20, choices=USER_ROLE, default='STUDENT')

    def __str__(self):
        return self.full_name

class Teacher(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='teacher')
    phone_number = PhoneNumberField(region='KG', default='+996')
    full_name = models.CharField(max_length=50)
    profile_picture = models.ImageField(upload_to='profiles', null=True, blank=True)
    bio = models.TextField(null=True, blank=True)
    user_role = models.CharField(max_length=20, choices=USER_ROLE, default='TEACHER')

    def __str__(self):
        return self.full_name


class Category(models.Model):
    category_name = models.CharField(max_length=30, unique=True)

    def __str__(self):
        return self.category_name


class Subcategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    subcategory_name = models.CharField(max_length=30, unique=True)

    def __str__(self):
        return (f'{self.category}: {self.subcategory_name}')



class Course(models.Model):
    course_name = models.CharField(max_length=30)
    description = models.TextField()
    sub_category = models.ForeignKey(Subcategory, on_delete=models.CASCADE)
    LEVEL = (
    ('ELEMENTARY', 'ELEMENTARY'),
    ('INTERMEDIATE', 'INTERMEDIATE'),
    ('ADVANCED', 'ADVANCED')
    )
    level = models.CharField(max_length=30, choices=LEVEL, default='ELEMENTARY')
    price = models.DecimalField(max_digits=7, decimal_places=2, null=True, blank=True)
    created_by = models.DateField(auto_now=True)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)

    def __str__(self):
        return self.course_name

    def get_avg_rating(self):
        reviews = self.reviews.all()
        if reviews.exists():
            return sum([i.rating for i in reviews]) / reviews.count()
        return 0

    def get_count_rating(self):
        reviews = self.reviews.all()
        if reviews.exists():
            return reviews.count()
        return 0


class Lesson(models.Model):
    title = models.CharField(max_length=30)
    video_url = URLField()
    content = models.TextField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE)


class Assignment(models.Model):
    title = models.CharField(max_length=30)
    description = models.TextField()
    due_date = models.DateField()
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)


class AnswerAssignment(models.Model):
    students = models.ForeignKey(Student, on_delete=models.CASCADE)
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE)
    content = models.TextField(null=True, blank=True)
    file = models.FileField(null=True, blank=True)



class Exam(models.Model):
    title = models.CharField(max_length=50)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    passing_score = models.PositiveSmallIntegerField()
    duration = models.CharField()

    def __str__(self):
        return self.title

class Questions(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    name = models.CharField(max_length=64)

    def __str__(self):
        return self.name

class Variant(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    questions = models.ForeignKey(Questions, on_delete=models.CASCADE)
    VARIANT = (
    ('A', 'A'),
    ('B', 'B'),
    ('C', 'C'),
    ('D', 'D')
    )
    variant_type = models.CharField(max_length=5, choices=VARIANT)
    variant_text = models.CharField(max_length=100)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)



class Certificate(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    issued_at = models.DateField(auto_now=True)
    certificate_url = models.URLField()


class Review(models.Model):
    user = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='reviews')
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 6)], null=True, blank=True)
    comment = models.TextField(null=True, blank=True)









