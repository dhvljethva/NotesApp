from django.urls import path
from .views import (
    NoteListView, NoteDetailView, NoteCreateView, 
    NoteUpdateView, NoteDeleteView, CategoryCreateView, SignupView,
    HomeView, ContactView, StaffLoginView, StaffDashboardView,
    NoteApproveView, NoteDeclineView, AdminDashboardView, UserToggleStatusView
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('dashboard/', NoteListView.as_view(), name='note-list'),
    path('contact/', ContactView.as_view(), name='contact'),
    path('note/<int:pk>/', NoteDetailView.as_view(), name='note-detail'),
    path('note/new/', NoteCreateView.as_view(), name='note-create'),
    path('note/<int:pk>/update/', NoteUpdateView.as_view(), name='note-update'),
    path('note/<int:pk>/delete/', NoteDeleteView.as_view(), name='note-delete'),
    path('category/new/', CategoryCreateView.as_view(), name='category-create'),
    path('signup/', SignupView.as_view(), name='signup'),
    path('staff/login/', StaffLoginView.as_view(), name='staff-login'),
    path('staff/dashboard/', StaffDashboardView.as_view(), name='staff-dashboard'),
    path('note/<int:pk>/approve/', NoteApproveView.as_view(), name='note-approve'),
    path('note/<int:pk>/decline/', NoteDeclineView.as_view(), name='note-decline'),
    path('admin-panel/', AdminDashboardView.as_view(), name='admin-dashboard'),
    path('user/<int:pk>/toggle-status/', UserToggleStatusView.as_view(), name='user-toggle-status'),
]
