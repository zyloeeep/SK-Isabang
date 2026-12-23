from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .decorators import DASHBOARD_ROLES


def get_landing_url(user):
    """Return the URL name where this user should land after signing in."""
    if user.role in DASHBOARD_ROLES:
        return 'dashboard_home'
    return 'home'


def login_view(request):
    # If the person is already signed in, send them to their landing page
    if request.user.is_authenticated:
        return redirect(get_landing_url(request.user))

    # The page they were trying to reach before being sent to the login page
    next_url = request.POST.get('next') or request.GET.get('next', '')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)

            # Only follow "next" if it points to our own site (prevents redirect attacks)
            if next_url and url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                return redirect(next_url)

            return redirect(get_landing_url(user))
    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form, 'next': next_url})


@require_POST
def logout_view(request):
    logout(request)
    return redirect('login')