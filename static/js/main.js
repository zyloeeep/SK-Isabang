// Mobile menu toggle
document.addEventListener('DOMContentLoaded', function () {
    const menuButton = document.getElementById('menu-button');
    const mobileMenu = document.getElementById('mobile-menu');

    if (!menuButton || !mobileMenu) {
        return;
    }

    menuButton.addEventListener('click', function () {
        const isHidden = mobileMenu.classList.toggle('hidden');
        menuButton.setAttribute('aria-expanded', String(!isHidden));
    });
});


// Dashboard sidebar toggle (phones and tablets)
document.addEventListener('DOMContentLoaded', function () {
    const sidebar = document.getElementById('sidebar');
    const overlay = document.getElementById('sidebar-overlay');
    const toggleButton = document.getElementById('sidebar-toggle');

    if (!sidebar || !overlay || !toggleButton) {
        return;
    }

    function toggleSidebar() {
        sidebar.classList.toggle('-translate-x-full');
        overlay.classList.toggle('hidden');
    }

    toggleButton.addEventListener('click', toggleSidebar);
    overlay.addEventListener('click', toggleSidebar);
});


// Show / hide password buttons
document.addEventListener('DOMContentLoaded', function () {
    const toggleButtons = document.querySelectorAll('[data-toggle-password]');

    toggleButtons.forEach(function (button) {
        const input = document.getElementById(button.dataset.togglePassword);
        const showIcon = button.querySelector('[data-icon-show]');
        const hideIcon = button.querySelector('[data-icon-hide]');

        if (!input) {
            return;
        }

        button.addEventListener('click', function () {
            const isHidden = input.type === 'password';

            input.type = isHidden ? 'text' : 'password';
            showIcon.classList.toggle('hidden', isHidden);
            hideIcon.classList.toggle('hidden', !isHidden);
            button.setAttribute('aria-pressed', String(isHidden));
            button.setAttribute('aria-label', isHidden ? 'Hide password' : 'Show password');
        });
    });
});


// Delete confirmation pop-up
document.addEventListener('DOMContentLoaded', function () {
    const modal = document.getElementById('delete-modal');
    const form = document.getElementById('delete-modal-form');
    const nameLabel = document.getElementById('delete-modal-name');

    if (!modal || !form || !nameLabel) {
        return;
    }

    let lastButton = null;

    function openModal(button) {
        lastButton = button;
        form.action = button.dataset.deleteUrl;
        nameLabel.textContent = button.dataset.deleteTitle;
        modal.classList.remove('hidden');
        modal.classList.add('flex');
        modal.querySelector('[data-delete-cancel]').focus();
    }

    function closeModal() {
        modal.classList.add('hidden');
        modal.classList.remove('flex');
        if (lastButton) {
            lastButton.focus();
        }
    }

    // Open when a Delete button is clicked
    document.addEventListener('click', function (event) {
        const button = event.target.closest('[data-delete-url]');
        if (button) {
            openModal(button);
        }
    });

    // Close with Cancel, or by clicking the dark area outside the box
    modal.addEventListener('click', function (event) {
        if (event.target === modal || event.target.closest('[data-delete-cancel]')) {
            closeModal();
        }
    });

    // Close with the Escape key
    document.addEventListener('keydown', function (event) {
        if (event.key === 'Escape' && !modal.classList.contains('hidden')) {
            closeModal();
        }
    });
});