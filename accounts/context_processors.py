from .permissions import MODULE_ACCESS


def module_access(request):
    """Give every template a set of the modules the signed-in user may open."""
    user = request.user
    if not user.is_authenticated:
        return {}

    allowed = {name for name, roles in MODULE_ACCESS.items() if user.role in roles}
    return {'allowed_modules': allowed}