// Dark Mode Toggle Implementation
(function() {
    'use strict';

    const STORAGE_KEY = 'darkMode';
    const toggleBtn = document.getElementById('darkModeToggle');
    const toggleIcon = toggleBtn.querySelector('.toggle-icon');

    // Check for saved user preference or default to light mode
    function getInitialTheme() {
        const savedTheme = localStorage.getItem(STORAGE_KEY);
        if (savedTheme !== null) {
            return savedTheme === 'true';
        }
        // Check system preference
        return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
    }

    // Apply the theme to the document
    function applyTheme(isDark) {
        if (isDark) {
            document.documentElement.setAttribute('data-theme', 'dark');
            toggleIcon.textContent = '☀️';
            toggleBtn.setAttribute('aria-label', 'Switch to light mode');
        } else {
            document.documentElement.removeAttribute('data-theme');
            toggleIcon.textContent = '🌙';
            toggleBtn.setAttribute('aria-label', 'Switch to dark mode');
        }
    }

    // Toggle dark mode
    function toggleDarkMode() {
        const isDark = document.documentElement.hasAttribute('data-theme');
        const newState = !isDark;

        applyTheme(newState);
        localStorage.setItem(STORAGE_KEY, newState);
    }

    // Initialize theme on page load
    const isDarkMode = getInitialTheme();
    applyTheme(isDarkMode);

    // Add click event listener to toggle button
    toggleBtn.addEventListener('click', toggleDarkMode);

    // Listen for system theme changes
    if (window.matchMedia) {
        window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', (e) => {
            // Only apply system preference if user hasn't manually set a preference
            if (localStorage.getItem(STORAGE_KEY) === null) {
                applyTheme(e.matches);
            }
        });
    }
})();
