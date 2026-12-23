# Which roles may open each dashboard module.
# Change a list here and both the sidebar and the views follow it.
_SECRETARY_LEVEL = ('super_admin', 'chairperson', 'secretary')
_WITH_TREASURER = ('super_admin', 'chairperson', 'secretary', 'treasurer')

MODULE_ACCESS = {
    'youth': _SECRETARY_LEVEL,
    'announcements': _SECRETARY_LEVEL,
    'programs': _SECRETARY_LEVEL,
    'events': _SECRETARY_LEVEL,
    'registrations': _SECRETARY_LEVEL,
    'attendance': _SECRETARY_LEVEL,
    'documents': _SECRETARY_LEVEL,
    'officials': _SECRETARY_LEVEL,
    'messages': _SECRETARY_LEVEL,
    'projects': _WITH_TREASURER,
    'transparency': _WITH_TREASURER,
    'activity_logs': ('super_admin', 'chairperson'),
    'users': ('super_admin',),
}