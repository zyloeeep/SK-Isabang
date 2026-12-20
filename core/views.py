from django.shortcuts import render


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