from .models import  (Teacher, Category, Subcategory, Course, Lesson, Assignment, AnswerAssignment,
                      Exam, Review)

from modeltranslation.translator import TranslationOptions,register

@register(Teacher)
class TeacherTranslationOptions(TranslationOptions):
    fields = ('bio', )

@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name', )

@register(Subcategory)
class SubcategoryTranslationOptions(TranslationOptions):
    fields = ('subcategory_name',)

@register(Course)
class CourseTranslationOptions(TranslationOptions):
    fields = ('course_name', 'description')

@register(Lesson)
class LessonTranslationOptions(TranslationOptions):
    fields = ('title',)

@register(Assignment)
class AssignmentTranslationOptions(TranslationOptions):
    fields = ('title', 'description')

@register(AnswerAssignment)
class ExamTranslationOptions(TranslationOptions):
    fields = ('content',)

@register(Exam)
class AnswerAssignmentTranslationOptions(TranslationOptions):
    fields = ('title',)

@register(Review)
class ReviewTranslationOptions(TranslationOptions):
    fields = ('comment', )

