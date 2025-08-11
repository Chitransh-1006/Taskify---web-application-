Taskify – Your Personal Task Manager


Overview:

Taskify is a clean and responsive task management web application built with Django and JavaScript.
It’s designed to help users organize their daily activities, track progress, and stay productive — without getting lost in clutter.

The app features user authentication, priority and category tagging, due date tracking, dashboard analytics, pagination, and even a dark mode toggle.
Unlike simple to-do apps, Taskify offers real-time task status updates (AJAX) and detailed filtering options, making it a complete productivity solution.

Distinctiveness and Complexity
Taskify is distinct from other CS50W projects because it’s not a social network (like Project 4) or e-commerce site (like Project 2).
It’s a productivity tool built from scratch with unique features that combine design, interactivity, and real-time updates.


Key points of distinctiveness:

Advanced Task Management – Tasks can have priority levels, categories, and due dates.
Dashboard Analytics – See your total tasks, completed vs. pending counts, and overdue items at a glance.
Real-Time Status Toggle – Mark tasks as completed or pending instantly via AJAX without refreshing the page.
Dark Mode – Toggle between light and dark themes, with preference saved in localStorage.
Pagination & Filtering – Keep your task list manageable and easy to navigate.
Mobile Responsiveness – Works seamlessly on desktop, tablet, and mobile screens.


Complexity comes from:


Django authentication system with user-specific data separation.
Multiple models/views for CRUD operations and advanced filtering.
JavaScript-powered interactivity for real-time updates.
Use of Django pagination to handle large datasets.
CSS for theming and responsive design.

File Structure:

models.py – Defines the Task model with fields for title, description, priority, category, due date, and completion status.

views.py – Handles task display, creation, editing, deletion, status toggling (AJAX), and dashboard analytics.

urls.py – Routes for index, dashboard, completed/pending filters, CRUD actions, and AJAX endpoints.

templates/taskify/ – HTML templates for login, register, task list, add/edit task, and dashboard.

static/taskify/styles.css – Styles for light/dark mode and responsive layout.

static/taskify/script.js – JavaScript for dark mode toggle, AJAX status updates, and UI enhancements.

requirements.txt – Python dependencies for running the project.


Features: 


User Registration/Login/Logout
Add, Edit, and Delete Tasks
Priority & Category Selection
Due Date Tracking
Dashboard Statistics
Filter Completed/Pending Tasks
Dark Mode Toggle
Mobile-Friendly Layout



Requirements:
Django>=4.0

If you’re looking for a productivity tool that’s lightweight but powerful, Taskify gives you exactly what you need — organized tasks, visual stats, and a distraction-free interface.