from django.urls import path,include
from rest_framework import routers
from .views import  (UserViewSet, StudentViewSet, TeacherViewSet, CategoryViewSet, SubcategoryViewSet, CourseListViewSet,
                     CourseDetailViewSet, LessonViewSet, AssignmentViewSet, AnswerAssignmentViewSet, QuestionsViewSet,
                     VariantViewSet, ExamViewSet, CertificateViewSet, ReviewViewSet,
                     RegisterView, CustomLoginView, LogoutView,)

router = routers.DefaultRouter()

router.register(r'user',UserViewSet , basename='user'),
router.register(r'student',StudentViewSet , basename='student'),
router.register(r'teacher',TeacherViewSet , basename='teacher'),
router.register(r'category',CategoryViewSet , basename='category'),
router.register(r'sub_category',SubcategoryViewSet , basename='sub_category'),
router.register(r'lesson',LessonViewSet , basename='lesson'),
router.register(r'assignment',AssignmentViewSet , basename='assignment'),
router.register(r'answer_assignment',AnswerAssignmentViewSet , basename='answer_assignment'),
router.register(r'questions',QuestionsViewSet , basename='questions'),
router.register(r'variant',VariantViewSet , basename='variant'),
router.register(r'exam',ExamViewSet , basename='exam'),
router.register(r'certificate',CertificateViewSet , basename='certificate'),
router.register(r'review',ReviewViewSet , basename='review'),

urlpatterns = [
    path('', include(router.urls)),

    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('course/', CourseListViewSet.as_view(), name='course-list'),
    path('course/<int:pk>/', CourseDetailViewSet.as_view(), name='course-detail')
]