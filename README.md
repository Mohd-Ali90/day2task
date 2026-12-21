# Day 2 Task

## Overview

Day 2 Task is used to create a day entry and then keep track of your tasks within that day entry.

## Related Links

- **Backend API:** 

## Technologies Used

- 


## Features

- 


## Project Structure

```text
```


## Getting Started

### Prerequisites

Install:

- node.js
- MongoDB locally or a MongoDB Atlas account

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Mohd-Ali90/mr-tech-desk-backend
cd mr-tech-desk-backend
```

### 2. Install dependencies

```bash
npm install
```

### 3. Create the environment file

Create `.env` in the root directory:

```env
PORT=3000
MONGODB_URI=your-connection-string
CLIENT_URL=http://localhost:5173
JWT_SECRET=unique-password-no-one-would-guess
```


### 4. Start the development server

```bash
npm run dev
```

The API should be available at:

```text
http://localhost:3000
```

## Database Models

### User

| Field         | Type   | Rules                             |
|---------------|--------|-----------------------------------|
| "username"    | String | required , unique,trimmed         |
| "password"    | String | required                          |
| "email"       | String | required, unique, lowcase,trimmed |
| "phoneNumber" | Number | default:0                         |
| "role"        | String | admin or tech or customer         |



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

## API Base URL

Local development:

```text
http://localhost:3000
```

Production:

```text
https://mr-tech-desk-backend.onrender.com/
```

## Endpoints

### Tickets

| Method | Endpoint                           | Access     | Description           |
|--------|------------------------------------|------------|-----------------------|
| POST   | /tickets                           | Authorized | Create a ticket       |
| GET    | /                                  | Technician | List all tickets      |
| GET    | tickets/:ticketId                  | Authorized | Show ticket details   |
| PUT    | tickets/:ticketId                  | Technician | Update ticket         |
| DELETE | tickets/:ticketId                  | Authorized | Delete ticket         |
| POST   | tickets/:ticketId/replies          | Authorized | Create a reply        |
| DELETE | tickets/:ticketID/replies/:replyId | Authorized | Delete a reply        |
| GET    | tickets/my-tickets                 | Authorized | List personal tickets |




## Future Enhancements
1. 


## Credits
1. https://pixabay.com/videos/calendar-planner-appointment-9085/ planner background video by Padrinan
2. https://pixabay.com/photos/clouds-nature-sky-cumulus-weather-4215608/ cloud image by klickblick
3. https://pixabay.com/photos/arm-hand-write-planner-planning-1284248/ notebook planner image by Pexels
4. https://pixabay.com/photos/todo-lists-tasks-tasks-list-list-5238324/ todo list with laptop image by viarami
5. https://pixabay.com/photos/note-sticky-notes-stickies-notes-1925752/ stick notes on wall by Monfocus
