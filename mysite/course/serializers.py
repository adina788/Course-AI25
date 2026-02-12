from rest_framework import serializers
from .models import (User, Student, Teacher, Category, Subcategory, Course, Lesson, Assignment, AnswerAssignment, Questions,
                     Variant, Exam, Certificate, Review)

from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'age',
                  'phone_number']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserSerializers(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'


class StudentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'


class TeacherSerializers(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = ['full_name']


class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class SubcategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Subcategory
        fields = ['subcategory_name']


class CourseListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['course_name', 'price']




class LessonSerializers(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = '__all__'


class AssignmentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Assignment
        fields = '__all__'


class AnswerAssignmentSerializers(serializers.ModelSerializer):
    class Meta:
        model = AnswerAssignment
        fields = '__all__'


class QuestionsSerializers(serializers.ModelSerializer):
    class Meta:
        model = Questions
        fields = '__all__'


class VariantSerializers(serializers.ModelSerializer):
    class Meta:
        model = Variant
        fields = '__all__'


class ExamSerializers(serializers.ModelSerializer):
    class Meta:
        model = Exam
        fields = '__all__'


class CertificateSerializers(serializers.ModelSerializer):
    class Meta:
        model = Certificate
        fields = '__all__'


class ReviewSerializers(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'rating', 'comment']

class CourseDetailSerializers(serializers.ModelSerializer):
    teacher = TeacherSerializers()
    sub_category = SubcategorySerializers()
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = ['course_name', 'description', 'sub_category', 'level', 'price', 'created_by', 'teacher', 'get_avg_rating',
                  'get_count_rating']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()\

    def get_count_rating(self, obj):
        return obj.get_count_rating()