from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, View, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
from django.db.models import Q
from .models import Note, Category
from .forms import NoteForm, CategoryForm, SignupForm
from django.contrib.auth import login
from django.contrib.auth.models import User

class SignupView(CreateView):
    form_class = SignupForm
    template_name = 'registration/signup.html'
    success_url = reverse_lazy('note-list')

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return redirect(self.success_url)

class NoteListView(LoginRequiredMixin, ListView):
    model = Note
    template_name = 'notes/note_list.html'
    context_object_name = 'notes'

    def get_queryset(self):
        queryset = Note.objects.filter(user=self.request.user)
        query = self.request.GET.get('q')
        category_id = self.request.GET.get('category')
        
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query) | Q(content__icontains=query)
            )
        if category_id:
            queryset = queryset.filter(category_id=category_id)
            
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.filter(user=self.request.user)
        return context

class NoteDetailView(LoginRequiredMixin, DetailView):
    model = Note
    template_name = 'notes/note_detail.html'

    def get_queryset(self):
        return Note.objects.filter(user=self.request.user)

class NoteCreateView(LoginRequiredMixin, CreateView):
    model = Note
    form_class = NoteForm
    template_name = 'notes/note_form.html'
    success_url = reverse_lazy('note-list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class NoteUpdateView(LoginRequiredMixin, UpdateView):
    model = Note
    form_class = NoteForm
    template_name = 'notes/note_form.html'
    success_url = reverse_lazy('note-list')

    def get_queryset(self):
        return Note.objects.filter(user=self.request.user)

class NoteDeleteView(LoginRequiredMixin, DeleteView):
    model = Note
    template_name = 'notes/note_confirm_delete.html'
    success_url = reverse_lazy('note-list')

    def get_queryset(self):
        return Note.objects.filter(user=self.request.user)

class CategoryCreateView(LoginRequiredMixin, CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'notes/category_form.html'
    success_url = reverse_lazy('note-list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class HomeView(TemplateView):
    template_name = 'home.html'

class ContactView(TemplateView):
    template_name = 'contact.html'

class StaffLoginView(LoginView):
    template_name = 'registration/staff_login.html'
    
    def get_success_url(self):
        return reverse_lazy('staff-dashboard')

class StaffDashboardView(LoginRequiredMixin, UserPassesTestMixin, ListView):
    model = Note
    template_name = 'notes/staff_dashboard.html'
    context_object_name = 'all_notes'

    def test_func(self):
        return self.request.user.is_staff

    def get_queryset(self):
        return Note.objects.all().order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['user_count'] = User.objects.filter(is_staff=False).count()
        context['staff_count'] = User.objects.filter(is_staff=True).count()
        return context

class NoteApproveView(LoginRequiredMixin, UserPassesTestMixin, View):
    def test_func(self):
        return self.request.user.is_staff

    def post(self, request, pk):
        note = get_object_or_404(Note, pk=pk)
        note.status = 'approved'
        note.save()
        return redirect('staff-dashboard')

class NoteDeclineView(LoginRequiredMixin, UserPassesTestMixin, View):
    def test_func(self):
        return self.request.user.is_staff

    def post(self, request, pk):
        note = get_object_or_404(Note, pk=pk)
        note.status = 'declined'
        note.save()
        return redirect('staff-dashboard')

class AdminDashboardView(LoginRequiredMixin, UserPassesTestMixin, ListView):
    model = User
    template_name = 'notes/admin_dashboard.html'
    context_object_name = 'all_users'

    def test_func(self):
        return self.request.user.is_superuser

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_notes'] = Note.objects.count()
        context['pending_notes'] = Note.objects.filter(status='pending').count()
        context['all_notes'] = Note.objects.all().order_by('-created_at')
        return context

class UserToggleStatusView(LoginRequiredMixin, UserPassesTestMixin, View):
    def test_func(self):
        return self.request.user.is_superuser

    def post(self, request, pk):
        user = get_object_or_404(User, pk=pk)
        if user.is_superuser:
            return redirect('admin-dashboard')
        user.is_active = not user.is_active
        user.save()
        return redirect('admin-dashboard')
