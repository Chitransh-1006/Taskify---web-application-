document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("add-task-form");
    if (form) {
        form.addEventListener("submit", function(e) {
            if (!confirm("Do you want to add this task?")) {
                e.preventDefault();
            }
        });
    }
});
