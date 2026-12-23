from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST
from django.http import Http404
from accounts.decorators import role_required
from accounts.permissions import MODULE_ACCESS

from .forms import AnnouncementForm
from .models import Announcement


def _apply_publish_rules(announcement):
    """Keep the published date in step with the status."""
    if announcement.status == Announcement.Status.PUBLISHED:
        if announcement.published_at is None:
            announcement.published_at = timezone.now()
    else:
        announcement.published_at = None


@role_required(*MODULE_ACCESS['announcements'])
def announcement_list(request):
    announcements = Announcement.objects.select_related('author')

    # Search by title and filter by status (both optional)
    query = request.GET.get('q', '').strip()
    status = request.GET.get('status', '')

    if query:
        announcements = announcements.filter(title__icontains=query)
    if status in (Announcement.Status.DRAFT, Announcement.Status.PUBLISHED):
        announcements = announcements.filter(status=status)

    return render(request, 'dashboard/announcement_list.html', {
        'announcements': announcements,
        'query': query,
        'status': status,
    })


@role_required(*MODULE_ACCESS['announcements'])
def announcement_create(request):
    if request.method == 'POST':
        form = AnnouncementForm(request.POST)
        if form.is_valid():
            announcement = form.save(commit=False)
            announcement.author = request.user
            _apply_publish_rules(announcement)
            announcement.save()
            messages.success(request, 'Announcement saved.')
            return redirect('dashboard_announcements')
    else:
        form = AnnouncementForm()

    return render(request, 'dashboard/announcement_form.html', {
        'form': form,
        'heading': 'New Announcement',
        'button_label': 'Save announcement',
    })


@role_required(*MODULE_ACCESS['announcements'])
def announcement_update(request, pk):
    announcement = get_object_or_404(Announcement, pk=pk)

    if request.method == 'POST':
        form = AnnouncementForm(request.POST, instance=announcement)
        if form.is_valid():
            announcement = form.save(commit=False)
            _apply_publish_rules(announcement)
            announcement.save()
            messages.success(request, 'Announcement updated.')
            return redirect('dashboard_announcements')
    else:
        form = AnnouncementForm(instance=announcement)

    return render(request, 'dashboard/announcement_form.html', {
        'form': form,
        'heading': 'Edit Announcement',
        'button_label': 'Save changes',
    })


@role_required(*MODULE_ACCESS['announcements'])
@require_POST
def announcement_delete(request, pk):
    announcement = get_object_or_404(Announcement, pk=pk)
    announcement.delete()
    messages.success(request, 'Announcement deleted.')
    return redirect('dashboard_announcements')



def public_announcement_list(request):
    announcements = Announcement.objects.filter(status=Announcement.Status.PUBLISHED)
    return render(request, 'announcements/public_list.html', {
        'announcements': announcements,
    })


def public_announcement_detail(request, pk):
    announcement = get_object_or_404(Announcement, pk=pk)
    # Drafts are private: show "not found" instead of the page
    if announcement.status != Announcement.Status.PUBLISHED:
        raise Http404
    return render(request, 'announcements/public_detail.html', {
        'announcement': announcement,
    })