# Module 4 Project — Part 2: Study Tracker API Design

**Your Name:**
Cameron Cutler
**Date:**
12/3/2026

---

## The App: Study Tracker

Design a REST API for a "Study Tracker" app. Students can:

- Log study sessions (course, duration, notes)
- Set study goals (target hours per course per week)
- View their progress and summaries

---

## Section 1 — Resources

List the resources your API will manage. Suggested: Students, Courses, Study Sessions, Goals.

| Resource       | Key Attributes                                                                                     |
| -------------- | -------------------------------------------------------------------------------------------------- |
| Students       | `id`, `name`, `email`, `password_hash`, `created_at`                                               |
| Courses        | `course_id`, `course_name`, `description`, `created_at`                                            |
| Study Sessions | `session_id`, `student_id`, `course_id`, `duration_minutes`, `notes`, `session_date`, `created_at` |
| Goals          | `goal_id`, `student_id`, `course_id`, `target_hours_per_week`, `created_at`, `updated_at`          |

---

## Section 2 — Relationships

Describe how your resources relate to each other:

- Student ↔ Course: Many to Many
  - A student can study multiple courses, and a course can have multiple students through study sessions and goals.
- Student ↔ Study Session: One to Many
  - One student can create many study sessions, but each session belongs to one student
- Course ↔ Study Session: One to Many
  - One course can have many study sessions, but each session belongs to one course.
- Student ↔ Goal: One to many
  - A student can have several goals, usually one goal per course.
- Course ↔ Goal: One-to-many
  - A course can have a goal from each participating student.

---

## Section 3 — Endpoints

Design at least:

- Full CRUD for study_sessions (5 endpoints)
- 3+ endpoints for related resources
- 1+ filtering endpoint

| Method   | URI                                     | Description                                              | Auth Required? |
| -------- | --------------------------------------- | -------------------------------------------------------- | -------------- |
| `GET`    | `/study_sessions`                       | List all study sessions for the authenticated student.   | Yes            |
| `GET`    | `/study_sessions/{id}`                  | Retrieve one specific study session.                     | Yes            |
| `POST`   | `/study_sessions`                       | Create a new study session.                              | Yes            |
| `PUT`    | `/study_sessions/{id}`                  | Replace an existing study session.                       | Yes            |
| `DELETE` | `/study_sessions/{id}`                  | Delete a study session.                                  | Yes            |
| `GET`    | `/courses`                              | List available courses.                                  | No             |
| `GET`    | `/students/{id}/goals`                  | List the goals belonging to a specific student.          | Yes            |
| `POST`   | `/goals`                                | Create a weekly goal for a student and course.           | Yes            |
| `GET`    | `/students/{id}/progress`               | View a student's progress toward weekly goals.           | Yes            |
| `GET`    | `/students/{id}/study_sessions`         | List all study sessions belonging to a specific student. | Yes            |
| `GET`    | `/courses/{id}/study_sessions`          | List study sessions for a specific course.               | Yes            |
| `GET`    | `/study_sessions?course_id={course_id}` | Filter study sessions by course.                         | Yes            |

---

## Section 4 — Request/Response Schemas

### POST /study_sessions — Create a new session

**Request body:**

```json
{
  "course_id": 1,
  "duration_minutes": 90,
  "notes": "Reviewed REST resources and practiced API requests.",
  "session_date": "2026-12-03"
}
```

**Success response (201):**

```json
{
  "session_id": 42,
  "student_id": 7,
  "course_id": 1,
  "duration_minutes": 90,
  "notes": "Reviewed REST resources and practiced API requests.",
  "session_date": "2026-12-03",
  "created_at": "2026-12-03T18:30:00Z"
}
```

### GET /students/{id}/progress

**Response (200):**

```json
{
  "student_id": 7,
  "week_start": "2026-12-01",
  "courses": [
    {
      "course_id": 1,
      "course_name": "Python",
      "target_hours_per_week": 5,
      "hours_studied": 3.5,
      "remaining_hours": 1.5
    }
  ]
}
```

---

## Section 5 — Authentication

| Endpoint                    | Auth Required | Notes |
| --------------------------- | ------------- | ----- |
| GET /courses                | No | Courses are public reference data. |
| POST /study_sessions        | Yes | The session must belong to the authenticated student. |
| GET /students/{id}/progress | Yes | A student may only view their own progress unless they are an administrator. |
| DELETE /study_sessions/{id} | Yes | The authenticated student must own the session before deleting it. |

**Auth method and rationale:**

> Use bearer authentication with JWT access tokens. The client sends the token in the `Authorization: Bearer <token>` header. JWT authentication lets the API identify the student on protected requests and apply authorization checks so students cannot read or modify another student's sessions or goals.

---

## Section 6 — Error Responses for POST /study_sessions

| Status Code | When it occurs |
| ----------- | -------------- |
| 201 | The study session was created successfully. |
| 400 | The request body is malformed, such as invalid JSON or missing required JSON syntax. |
| 401 | The request is missing a valid JWT access token or the token has expired. |
| 404 | The referenced course does not exist or is unavailable. |
| 422 | The JSON is valid, but a field fails validation, such as a negative or missing duration. |
