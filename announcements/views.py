from django.contrib import messages
from django.shortcuts import redirect, render
from django.utils import timezone

from accounts.decorators import role_required
from accounts.permissions import MODULE_ACCESS

from .forms import AnnouncementForm
from .models import Announcement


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
            if announcement.status == Announcement.Status.PUBLISHED:
                announcement.published_at = timezone.now()
            announcement.save()
            messages.success(request, 'Announcement saved.')
            return redirect('dashboard_announcements')
    else:
        form = AnnouncementForm()

    return render(request, 'dashboard/announcement_form.html', {'form': form})