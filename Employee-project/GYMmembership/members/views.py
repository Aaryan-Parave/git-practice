from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView,
)
from .forms import MemberForm
from .models import Member


class MemberListView(ListView):
    """Display all gym members and their membership plans."""

    model = Member
    queryset = Member.objects.select_related('membership').all()
    template_name = 'members/member_list.html'
    context_object_name = 'members'


class MemberCreateView(CreateView):
    """Create a new gym member."""

    model = Member
    form_class = MemberForm
    template_name = 'members/member_form.html'
    success_url = reverse_lazy('member_list')


class MemberUpdateView(UpdateView):
    """Update an existing gym member."""

    model = Member
    form_class = MemberForm
    template_name = 'members/member_form.html'
    success_url = reverse_lazy('member_list')


class MemberDeleteView(DeleteView):
    """Delete an existing gym member after confirmation."""

    model = Member
    template_name = 'members/member_delete.html'
    success_url = reverse_lazy('member_list')
