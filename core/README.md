# Productivity Management Dashboard API

# Description:
A Django REST API for managing tasks, tracking productivity, and providing analytics.

# Tech Stack:
- Django 4.2
- Django REST Framework
- PostgreSQL
- JWT Authentication
- django-filter

# Features Implemented:
- User registration & JWT authentication
- Task CRUD (create, read, update, delete)
- Task filtering & search
- Dashboard API:
   - Total tasks
   - Completed, pending, overdue tasks
   - Completion rate
   - Tasks completed per day/week
   - Average completion time
   - Most common priority
- Logging for create, update, delete operations

# API Endpoints:
Method	Endpoint	Description	Auth Required
POST	/api/register/	Create new user	No
POST	/api/token/	Get JWT token	No
POST	/api/token/refresh/	Refresh JWT token	No
GET	/api/tasks/	List all tasks of logged-in user	Yes
POST	/api/tasks/	Create a new task	Yes
GET	/api/tasks/<id>/	Retrieve a task	Yes
PUT	/api/tasks/<id>/	Update a task	Yes
PATCH	/api/tasks/<id>/	Partially update a task	Yes
DELETE	/api/tasks/<id>/	Delete a task	Yes
GET	/api/dashboard/	Get aggregated task statistics	Yes