from django.shortcuts import render


def home(request):
    # SAMPLE DATA ONLY. We will replace this with real events from the database later.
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
    return render(request, 'core/home.html', {'upcoming_events': upcoming_events})