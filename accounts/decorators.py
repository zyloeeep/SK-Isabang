from functools import wraps

from django.contrib.auth.views import redirect_to_login
from django.core.exceptions import PermissionDenied

# Roles allowed to open the admin dashboard.
# The 'youth' role (public users) is not in this list on purpose.
DASHBOARD_ROLES = ('super_admin', 'chairperson', 'secretary', 'treasurer', 'staff')


def role_required(*allowed_roles):
    """Allow a view only for signed-in users who have one of the allowed roles."""
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            # Not signed in: send to the login page
            if not request.user.is_authenticated:
                return redirect_to_login(request.get_full_path())
            # Signed in but wrong role: show the 403 "not allowed" page
            if request.user.role not in allowed_roles:
                raise PermissionDenied
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator


# Ready-made version for the dashboard
dashboard_access_required = role_required(*DASHBOARD_ROLES)