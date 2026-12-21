// Dashboard charts (Chart.js)
document.addEventListener('DOMContentLoaded', function () {
    const dataElement = document.getElementById('chart-data');
    if (!dataElement || typeof Chart === 'undefined') {
        return;
    }

    const chartData = JSON.parse(dataElement.textContent);

    function total(values) {
        return values.reduce(function (sum, value) {
            return sum + value;
        }, 0);
    }

    function showNote(noteId, isEmpty) {
        const note = document.getElementById(noteId);
        if (note && isEmpty) {
            note.classList.remove('hidden');
        }
    }

    // Chart 1: event registrations per month (bar)
    const registrationsCanvas = document.getElementById('registrations-chart');
    if (registrationsCanvas) {
        new Chart(registrationsCanvas, {
            type: 'bar',
            data: {
                labels: chartData.registration_labels,
                datasets: [{
                    label: 'Registrations',
                    data: chartData.registration_values,
                    backgroundColor: '#183E70',
                    borderRadius: 6
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { display: false } },
                scales: {
                    y: { beginAtZero: true, ticks: { precision: 0 } }
                }
            }
        });
        showNote('registrations-note', total(chartData.registration_values) === 0);
    }

    // Chart 2: projects by status (doughnut)
    const projectsCanvas = document.getElementById('projects-chart');
    if (projectsCanvas) {
        const projectsEmpty = total(chartData.project_values) === 0;

        new Chart(projectsCanvas, {
            type: 'doughnut',
            data: {
                labels: projectsEmpty ? ['No data yet'] : chartData.project_labels,
                datasets: [{
                    data: projectsEmpty ? [1] : chartData.project_values,
                    backgroundColor: projectsEmpty
                        ? ['#E2E8F0']
                        : ['#E7B52E', '#168FC4', '#F18A3B', '#27A85A']
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: { position: 'bottom' },
                    tooltip: { enabled: !projectsEmpty }
                }
            }
        });
        showNote('projects-note', projectsEmpty);
    }
});