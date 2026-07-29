# User Profiles

A simple web application for users to showcase their work and information.

## Features

- **Profile Display**: View user information including name, title, location, and bio
- **Work Showcase**: Display projects and work with tags
- **Skills Section**: Highlight technical skills and competencies
- **Contact Links**: Easy access to GitHub, LinkedIn, and email
- **Editable Profiles**: Users can update their profile information through a simple form
- **Local Storage**: Profile data persists across browser sessions

## Usage

1. Open `index.html` in a web browser
2. View the default profile or edit it using the form at the bottom
3. Fill in your information in the edit form:
   - Name
   - Job Title
   - Location
   - Bio
4. Click "Update Profile" to save changes
5. Your profile data is automatically saved to browser's local storage

## Files

- `index.html` - Main HTML page with profile structure
- `styles.css` - Styling and responsive design
- `profile.js` - JavaScript for profile management and interactivity

## Profile Data Structure

The profile system supports the following information:

```javascript
{
    name: String,
    title: String,
    location: String,
    bio: String,
    picture: String (URL),
    work: Array of {
        title: String,
        description: String,
        tags: Array of Strings
    },
    skills: Array of Strings,
    contact: {
        github: String (URL),
        linkedin: String (URL),
        email: String
    }
}
```

## Customization

You can customize the profile by:
- Editing the default profile data in `profile.js`
- Modifying colors and styles in `styles.css`
- Adding new sections in `index.html`

## Browser Compatibility

Works in all modern browsers that support:
- ES6 JavaScript
- CSS Grid
- Local Storage API
