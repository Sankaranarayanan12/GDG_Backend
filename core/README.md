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

## API Endpoints

| Method | Endpoint               | Description                        | Authentication |
|--------|------------------------|------------------------------------|----------------|
| POST   | `/api/register/`       | Register a new user                | No             |
| POST   | `/api/token/`          | Obtain JWT token                   | No             |
| POST   | `/api/token/refresh/`  | Refresh JWT token                  | No             |
| GET    | `/api/tasks/`          | List all tasks for logged-in user  | Yes            |
| POST   | `/api/tasks/`          | Create a new task                  | Yes            |
| GET    | `/api/tasks/<id>/`     | Retrieve a single task             | Yes            |
| PUT    | `/api/tasks/<id>/`     | Update an entire task              | Yes            |
| PATCH  | `/api/tasks/<id>/`     | Update part of a task              | Yes            |
| DELETE | `/api/tasks/<id>/`     | Delete a task                      | Yes            |
| GET    | `/api/dashboard/`      | Retrieve productivity dashboard    | Yes            |

### Search & Filtering
The `/api/tasks/` endpoint supports searching and filtering using query parameters:

- `search` → Search by task title or description
- `status` → Filter by task status (Pending, In Progress, Completed)
- `priority` → Filter by priority (Low, Medium, High)
- `deadline` → Filter by deadline date
- `tags` → Filter by task tags

