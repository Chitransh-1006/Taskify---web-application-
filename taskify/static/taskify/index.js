document.addEventListener('DOMContentLoaded', function() {
    // Status toggle
    document.querySelectorAll('.status-toggle').forEach(element => {
        element.addEventListener('click', function() {
            const taskId = this.getAttribute('data-task-id');
            toggleStatus(taskId);
        });
    });

    // Search functionality
    const searchBar = document.getElementById('search-bar');
    if (searchBar) {
        searchBar.addEventListener('input', function() {
            const searchTerm = this.value.toLowerCase();
            document.querySelectorAll('.task-card').forEach(task => {
                const text = task.textContent.toLowerCase();
                task.style.display = text.includes(searchTerm) ? 'block' : 'none';
            });
        });
    }

    // Dark mode toggle
    const darkModeToggle = document.getElementById('dark-mode-toggle');
    if (darkModeToggle) {
        darkModeToggle.addEventListener('click', function() {
            document.body.classList.toggle('dark');
            const isdark  =document.body.classList.contains('dark');
            localStorage.setItem('darkMode',isdark)
            this.textContent = isdark ? '☀️' : '🌙';
        });
    if (localStorage.getItem('darkMode') == 'true') {
            document.body.classList.add('dark');
            darkModeToggle.textContent = '☀️';
        };
    }
});

function toggleStatus(taskId) {
    fetch(`/toggle_complete/${taskId}/`, {
        method: 'POST',
        headers: {
            'X-CSRFToken': getCookie('csrftoken'),
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({})
    })
    .then(response => {
        if (!response.ok) throw new Error(`Network error: ${response.status}`);
        return response.json();
    })
    .then(data => {
        if (data.success) {
            const element = document.querySelector(`[data-task-id="${taskId}"]`);
            if (element) {
                element.textContent = `Status: ${data.new_status}`;
            }
        } else {
            console.error("Toggle failed:", data);
        }
    })
    .catch(error => console.error('Error:', error));
}



function getCookie(name) {
    let cookieValue = null;
    if (document.cookie) {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.startsWith(name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}