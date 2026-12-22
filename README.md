# Day 2 Task

## Overview

This repository contains the Python, Django and Postgres backend for **Day 2 Task**.

Day 2 Task is used to create a day entry and then keep track of your tasks within that day entry.

## Screenshots

![Screenshot-1](image-3.png)

![Screenshot-2](image-4.png)

## Technologies Used
1. Crispy Forms Bootstrap 5
2. Django
3. Python
4. PostGres
5. Bootstrap 3


## Features
1. User Registration
2. Login and Logout
3. Admin Dashboard
4. Authentication middleware
5. CRUD API endpoints



## Getting Started
Install:

- python
- postgres
- crispy forms bootstrap 5

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Mohd-Ali90/day2task
cd day2task
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create the environment file

Create `.env` in the root directory:

```env
DB_NAME=your-database-name
DB_PASSWORD=your-database-password
```


### 4. Start the development server

```bash
python manage.py runserver
```

## Entity Relationships

![ERD diagram](image-2.png)

## User Stories
1. As a user, I should be able to create a day entry. 
2. As a user, I should be able to update a day entry.
3. As a user, I should be able to delete a day entry.
4. As a user , I should be able to create a task for a day.
5. As a user , I should be able to list all tasks for all days.
6. As a user, I should be able to list tasks for a sepcefic day. 
7. As a user , I should be able to delete a task.
8. As a user , I should be able to update a task.
9. As a user, I should be able to see the full progress of tasks on a specefic day.
10. As a user, I should be able to mark a task as done. 
11. As a user , I should be able to set the priority of a task.
12. As a user , I should be able to add notes to the task.
13. As a user , I should be able to delete notes from the task.
14. As a user, I should be able to highlight a task. 
15. As a user, I should be able to view the notes for a specefic task.

## Routes

| Route                         | Description                      |
|-------------------------------|----------------------------------|
| ''                            | Homepage                         |
| 'auth/signup/'                | Sign up page                     |
| 'auth/login/'                 | Login Page                       |
| 'days/'                       | Days list page                   |
| 'days/create'                 | Create a Day Entry page          |
| 'days/<int:id>'               | View details of Day Entry        |
| 'days/<int:id>/delete/'       | Delete a day entry               |
| 'days/<int:id>/edit/'         | Edit a Day Entry                 |
| 'tasks/create'                | Create a Task page               |
| 'alldaysalltasks/'            | Show all days and all tasks page |
| 'tasks/<int:id>/'             | Show Task details page           |
| 'tasks/<int:task_id>/toggle/' | Toggle isDone for a Task         |
| 'tasks/<int:id>/edit/'        | Edit a Task                      |
| 'tasks/<int:id>/delete/'      | Delete a Task                    |
| 'notes/create'                | Create a Note                    |
| 'notes/<int:id>/delete/'      | Delete a Note                    |

## Database Models

### User

| Field       | Type   | Rules                       |
| ----------- | ------ | --------------------------- |
| `username`  | String | Required, unique, trimmed   |
| `password`  | String | Required, hashed            |
| `role`      | String | `user` or `admin`           |
| `created_at`| Date   | Generated automatically     |
| `updated_at`| Date   | Generated automatically     |

### Day

| Field        | Type         | Rules                           |
|--------------|--------------|---------------------------------|
| 'date'       | DateField    |                                 |
| 'day_name'   | IntegerField | 1-Sunday...7-Saturday           |
| 'created_by" | Foriegn Key  | (get_user_model,'days_created') |

### Task

| Field         | Type         | Rules                            |
|---------------|--------------|----------------------------------|
| 'title'       | Charfield    | maxLength:80,null:False          |
| 'time'        | TimeField    |                                  |
| 'description' | Charfield    | maxLength:250,null:false         |
| 'priority'    | IntegerField | 1-Low 2-Medium 3-High            |
| 'isDone'      | BooleanField |                                  |
| 'highlighted' | BooleanField |                                  |
| 'created_by'  | Foriegn Key  | (get_user_model),'tasks_created' |
| 'day'         | Foriegn Key  | (Day_related_name='tasks')       |

## Note

| Field        | Type        | Rules                            |
|--------------|-------------|----------------------------------|
| 'body'       | CharField   | maxLength:200,null:False         |
| 'task'       | Foriegn Key | (Task,related_name='notes')      |
| 'created_by' | Foriegn Key | (get_user_model),'notes_created' |


## Future Enhancements
1. Task-Sharing
2. Better Styling
3. More clarification on dates / times (Start time/date , End time/date) 
4. Reminders

## Credits
1. https://pixabay.com/videos/calendar-planner-appointment-9085/ planner background video by Padrinan
2. https://pixabay.com/photos/clouds-nature-sky-cumulus-weather-4215608/ cloud image by klickblick
3. https://pixabay.com/photos/arm-hand-write-planner-planning-1284248/ notebook planner image by Pexels
4. https://pixabay.com/photos/todo-lists-tasks-tasks-list-list-5238324/ todo list with laptop image by viarami
5. https://pixabay.com/photos/note-sticky-notes-stickies-notes-1925752/ stick notes on wall by Monfocus
