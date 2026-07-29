// User profile data structure
let userProfile = {
    name: 'John Doe',
    title: 'Software Engineer',
    location: 'San Francisco, CA',
    bio: 'Passionate developer with 5+ years of experience building web applications. I love creating intuitive user experiences and solving complex problems.',
    picture: 'https://via.placeholder.com/150',
    work: [
        {
            title: 'Project Alpha',
            description: 'A web application for task management',
            tags: ['JavaScript', 'React']
        },
        {
            title: 'Project Beta',
            description: 'API service for real-time data processing',
            tags: ['Python', 'Django']
        }
    ],
    skills: ['JavaScript', 'Python', 'React', 'Node.js', 'Git', 'SQL'],
    contact: {
        github: 'https://github.com/johndoe',
        linkedin: 'https://linkedin.com/in/johndoe',
        email: 'john@example.com'
    }
};

// Load profile data from localStorage if available
function loadProfile() {
    const savedProfile = localStorage.getItem('userProfile');
    if (savedProfile) {
        userProfile = JSON.parse(savedProfile);
    }
    displayProfile();
}

// Save profile data to localStorage
function saveProfile() {
    localStorage.setItem('userProfile', JSON.stringify(userProfile));
}

// Display profile data on the page
function displayProfile() {
    document.getElementById('userName').textContent = userProfile.name;
    document.getElementById('userTitle').textContent = userProfile.title;
    document.getElementById('userLocation').textContent = userProfile.location;
    document.getElementById('userBio').textContent = userProfile.bio;
    document.getElementById('profilePicture').src = userProfile.picture;

    // Display work
    const workGrid = document.getElementById('workGrid');
    workGrid.innerHTML = userProfile.work.map(item => `
        <div class="work-item">
            <h4>${item.title}</h4>
            <p>${item.description}</p>
            ${item.tags.map(tag => `<span class="tag">${tag}</span>`).join('')}
        </div>
    `).join('');

    // Display skills
    const skillsContainer = document.getElementById('skillsContainer');
    skillsContainer.innerHTML = userProfile.skills.map(skill =>
        `<span class="skill">${skill}</span>`
    ).join('');
}

// Handle form submission
document.getElementById('profileForm').addEventListener('submit', function(e) {
    e.preventDefault();

    const name = document.getElementById('nameInput').value;
    const title = document.getElementById('titleInput').value;
    const location = document.getElementById('locationInput').value;
    const bio = document.getElementById('bioInput').value;

    if (name) userProfile.name = name;
    if (title) userProfile.title = title;
    if (location) userProfile.location = location;
    if (bio) userProfile.bio = bio;

    saveProfile();
    displayProfile();

    // Clear form
    document.getElementById('profileForm').reset();

    // Show success message
    alert('Profile updated successfully!');
});

// Load profile on page load
document.addEventListener('DOMContentLoaded', loadProfile);
