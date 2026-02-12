from django.contrib import admin
from .models import (User, Student, Teacher, Category, Subcategory, Course, Lesson, Assignment, AnswerAssignment, Questions,
                     Variant, Exam, Certificate, Review)
from modeltranslation.admin import TranslationAdmin

@admin.register(Teacher, Category, Subcategory, Course, Lesson, Assignment, AnswerAssignment,
                      Exam, Review)
class AllAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

admin.site.register(User)
admin.site.register(Student)
admin.site.register(Questions)
admin.site.register(Variant)
admin.site.register(Certificate)
