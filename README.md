# Dark Mode Demo

A simple web application demonstrating dark mode toggle functionality.

## Features

- **Toggle Dark Mode**: Switch between light and dark themes with a single click
- **Persistent Preference**: Your theme choice is saved in localStorage and remembered across sessions
- **System Preference Support**: Respects your system's dark mode preference on first visit
- **Smooth Transitions**: Theme changes are animated smoothly for a polished user experience
- **Accessible**: Includes proper ARIA labels for screen readers

## Usage

Simply open `index.html` in your web browser and click the moon/sun icon in the header to toggle between light and dark modes.

## Files

- `index.html` - Main HTML structure
- `style.css` - Styling with CSS custom properties for theming
- `script.js` - Dark mode toggle logic and preference management

## Implementation Details

The dark mode implementation uses:
- CSS custom properties (CSS variables) for easy theme switching
- `data-theme` attribute on the document root to toggle themes
- localStorage to persist user preference
- System preference detection using `prefers-color-scheme` media query
