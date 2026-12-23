from django.shortcuts import render
from accounts.decorators import dashboard_access_required, role_required
from accounts.permissions import MODULE_ACCESS

def home(request):
    # SAMPLE DATA ONLY. We will replace this with real data from the database later.
    upcoming_events = [
        {
            'title': 'SAMPLE: Youth Event Title',
            'date': 'Date to be announced',
            'venue': 'Barangay Isabang',
            'link': 'https://www.facebook.com/profile.php?id=61553684013380',
        },
        {
            'title': 'SAMPLE: Another Program Title',
            'date': 'Date to be announced',
            'venue': 'Barangay Isabang',
            'link': 'https://www.facebook.com/profile.php?id=61553684013380',
        },
        {
            'title': 'SAMPLE: Community Activity Title',
            'date': 'Date to be announced',
            'venue': 'Barangay Isabang',
            'link': 'https://www.facebook.com/profile.php?id=61553684013380',
        },
    ]

    latest_announcements = [
        {
            'category': 'Announcement',
            'title': 'SAMPLE: Announcement Title One',
            'date': 'Date to be announced',
            'summary': 'This is sample text. The real announcement summary will appear here.',
        },
        {
            'category': 'Youth Advisory',
            'title': 'SAMPLE: Announcement Title Two',
            'date': 'Date to be announced',
            'summary': 'This is sample text. The real announcement summary will appear here.',
        },
        {
            'category': 'Community Update',
            'title': 'SAMPLE: Announcement Title Three',
            'date': 'Date to be announced',
            'summary': 'This is sample text. The real announcement summary will appear here.',
        },
    ]

    return render(request, 'core/home.html', {
        'upcoming_events': upcoming_events,
        'latest_announcements': latest_announcements,
    })


def about(request):
    return render(request, 'core/about.html')


def officials(request):
    # SAMPLE DATA ONLY. Real officials will come from the database later.
    sk_officials = [
        {'name': 'SAMPLE: Name to be added', 'position': 'SK Chairperson', 'committee': 'Committee to be added'},
        {'name': 'SAMPLE: Name to be added', 'position': 'SK Kagawad', 'committee': 'Committee to be added'},
        {'name': 'SAMPLE: Name to be added', 'position': 'SK Kagawad', 'committee': 'Committee to be added'},
        {'name': 'SAMPLE: Name to be added', 'position': 'SK Kagawad', 'committee': 'Committee to be added'},
        {'name': 'SAMPLE: Name to be added', 'position': 'SK Kagawad', 'committee': 'Committee to be added'},
        {'name': 'SAMPLE: Name to be added', 'position': 'SK Kagawad', 'committee': 'Committee to be added'},
        {'name': 'SAMPLE: Name to be added', 'position': 'SK Kagawad', 'committee': 'Committee to be added'},
        {'name': 'SAMPLE: Name to be added', 'position': 'SK Kagawad', 'committee': 'Committee to be added'},
        {'name': 'SAMPLE: Name to be added', 'position': 'SK Secretary', 'committee': 'Committee to be added'},
        {'name': 'SAMPLE: Name to be added', 'position': 'SK Treasurer', 'committee': 'Committee to be added'},
    ]
    return render(request, 'core/officials.html', {'sk_officials': sk_officials})


def contact(request):
    return render(request, 'core/contact.html')


@dashboard_access_required
def dashboard_home(request):
    # Placeholder numbers. Real counts will come from the database in later phases.
    stats = {
        'total_youth': 0,
        'verified_youth': 0,
        'upcoming_events': 0,
        'event_registrations': 0,
        'ongoing_projects': 0,
        'completed_projects': 0,
    }

    # Placeholder chart data. All zeros until real records exist.
    chart_data = {
        'registration_labels': ['Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
        'registration_values': [0, 0, 0, 0, 0, 0],
        'project_labels': ['Proposed', 'Approved', 'Ongoing', 'Completed'],
        'project_values': [0, 0, 0, 0],
    }

    return render(request, 'dashboard/home.html', {
        'stats': stats,
        'chart_data': chart_data,
    })


@role_required(*MODULE_ACCESS['youth'])
def dashboard_youth(request):
    # SAMPLE DATA ONLY. Real youth records will come from the database later.
    youth_list = [
        {'name': 'SAMPLE: Youth One', 'age': '--', 'purok': '--', 'status': 'Verified'},
        {'name': 'SAMPLE: Youth Two', 'age': '--', 'purok': '--', 'status': 'Pending'},
        {'name': 'SAMPLE: Youth Three', 'age': '--', 'purok': '--', 'status': 'Verified'},
    ]
    return render(request, 'dashboard/youth_list.html', {'youth_list': youth_list})