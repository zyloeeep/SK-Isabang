from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from accounts.decorators import role_required
from accounts.permissions import MODULE_ACCESS

from .forms import ProgramForm
from .models import Program


@role_required(*MODULE_ACCESS['programs'])
def program_list(request):
    programs = Program.objects.select_related('author')

    # Search by title and filter by status (both optional)
    query = request.GET.get('q', '').strip()
    status = request.GET.get('status', '')

    if query:
        programs = programs.filter(title__icontains=query)
    if status in (Program.Status.DRAFT, Program.Status.PUBLISHED):
        programs = programs.filter(status=status)

    return render(request, 'dashboard/program_list.html', {
        'programs': programs,
        'query': query,
        'status': status,
    })


@role_required(*MODULE_ACCESS['programs'])
def program_create(request):
    if request.method == 'POST':
        form = ProgramForm(request.POST)
        if form.is_valid():
            program = form.save(commit=False)
            program.author = request.user
            program.save()
            messages.success(request, 'Program saved.')
            return redirect('dashboard_programs')
    else:
        form = ProgramForm()

    return render(request, 'dashboard/program_form.html', {
        'form': form,
        'heading': 'New Program',
        'button_label': 'Save program',
    })


@role_required(*MODULE_ACCESS['programs'])
def program_update(request, pk):
    program = get_object_or_404(Program, pk=pk)

    if request.method == 'POST':
        form = ProgramForm(request.POST, instance=program)
        if form.is_valid():
            form.save()
            messages.success(request, 'Program updated.')
            return redirect('dashboard_programs')
    else:
        form = ProgramForm(instance=program)

    return render(request, 'dashboard/program_form.html', {
        'form': form,
        'heading': 'Edit Program',
        'button_label': 'Save changes',
    })


@role_required(*MODULE_ACCESS['programs'])
@require_POST
def program_delete(request, pk):
    program = get_object_or_404(Program, pk=pk)
    program.delete()
    messages.success(request, 'Program deleted.')
    return redirect('dashboard_programs')