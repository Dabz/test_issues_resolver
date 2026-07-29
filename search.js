// Search functionality
document.addEventListener('DOMContentLoaded', function() {
    const searchInput = document.getElementById('searchInput');
    const clearBtn = document.getElementById('clearBtn');
    const contentList = document.getElementById('contentList');
    const contentItems = document.querySelectorAll('.content-item');
    const noResults = document.getElementById('noResults');
    const resultsCount = document.getElementById('resultsCount');

    // Update results count
    function updateResultsCount(count, total, searchTerm) {
        if (searchTerm) {
            resultsCount.textContent = `Found ${count} of ${total} items`;
            resultsCount.style.display = 'block';
        } else {
            resultsCount.textContent = '';
            resultsCount.style.display = 'none';
        }
    }

    // Search function
    function performSearch() {
        const searchTerm = searchInput.value.toLowerCase().trim();
        let visibleCount = 0;
        const totalCount = contentItems.length;

        // Show/hide clear button
        if (searchTerm) {
            clearBtn.classList.add('visible');
        } else {
            clearBtn.classList.remove('visible');
        }

        // Filter content items
        contentItems.forEach(item => {
            const title = item.querySelector('h3').textContent.toLowerCase();
            const description = item.querySelector('p').textContent.toLowerCase();
            const tags = item.getAttribute('data-tags').toLowerCase();

            const searchableText = `${title} ${description} ${tags}`;

            if (searchTerm === '' || searchableText.includes(searchTerm)) {
                item.classList.remove('hidden');
                visibleCount++;

                // Highlight matching text
                if (searchTerm) {
                    highlightText(item, searchTerm);
                } else {
                    removeHighlight(item);
                }
            } else {
                item.classList.add('hidden');
                removeHighlight(item);
            }
        });

        // Show/hide no results message
        if (visibleCount === 0 && searchTerm !== '') {
            noResults.style.display = 'block';
            contentList.style.display = 'none';
        } else {
            noResults.style.display = 'none';
            contentList.style.display = 'grid';
        }

        // Update results count
        updateResultsCount(visibleCount, totalCount, searchTerm);
    }

    // Highlight matching text
    function highlightText(item, searchTerm) {
        const title = item.querySelector('h3');
        const description = item.querySelector('p');

        [title, description].forEach(element => {
            const originalText = element.textContent;
            const regex = new RegExp(`(${escapeRegex(searchTerm)})`, 'gi');
            const highlightedText = originalText.replace(regex, '<mark>$1</mark>');

            if (highlightedText !== originalText) {
                element.innerHTML = highlightedText;
            }
        });
    }

    // Remove highlight
    function removeHighlight(item) {
        const title = item.querySelector('h3');
        const description = item.querySelector('p');

        [title, description].forEach(element => {
            if (element.innerHTML.includes('<mark>')) {
                element.textContent = element.textContent;
            }
        });
    }

    // Escape special regex characters
    function escapeRegex(string) {
        return string.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    }

    // Clear search
    function clearSearch() {
        searchInput.value = '';
        searchInput.focus();
        performSearch();
    }

    // Event listeners
    searchInput.addEventListener('input', performSearch);
    clearBtn.addEventListener('click', clearSearch);

    // Handle Enter key
    searchInput.addEventListener('keydown', function(e) {
        if (e.key === 'Escape') {
            clearSearch();
        }
    });

    // Initial state
    updateResultsCount(contentItems.length, contentItems.length, '');
});
