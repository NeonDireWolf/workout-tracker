# Workout Tracker

[![Tests](https://github.com/NeonDireWolf/workout-tracker/actions/workflows/tests.yml/badge.svg)](https://github.com/NeonDireWolf/workout-tracker/actions/workflows/tests.yml)

A Flask-based workout tracker with a searchable library of 870+ exercises and full REST API. Logs sessions, tracks sets with weight, reps, and optional RPE, and persists everything in SQLite.

**Live demo:** https://workout-tracker-si05.onrender.com/

Note: hosted on Render's free tier. First request after 15 minutes of inactivity may take 30+ seconds to spin up. Database resets on redeploy.

## Features

- Create workouts with a name and date
- Search a library of 870+ exercises by name
- Add exercises to a workout and log sets (weight, reps, optional RPE)
- Delete workouts, exercises, or individual sets with cascade cleanup
- Fully functional REST API (GET, POST, DELETE)

## Screenshots

![Workout list and create form](screenshots/home.png)
*Home view with recent workouts and the create form.*

![Workout detail view](screenshots/workout-detail.png)
*Workout detail with multiple exercises and sets, each deletable.*

![Exercise search](screenshots/exercise-search.png)
*Searching the 870+ exercise library when adding an exercise to a workout.*

## Tech Stack

- **Backend:** Python 3.13, Flask, SQLite
- **Frontend:** Vanilla JavaScript, HTML, CSS, Pico.css
- **Deployment:** Gunicorn, Render

## Architecture Notes

- **Normalized schema:** four tables (`workouts`, `exercises`, `sets`, `exercise_library`) with foreign key relationships. Each exercise is stored once in the library rather than duplicated across sets.
- **Seeded exercise library:** on first boot the app seeds from the [free-exercise-db](https://github.com/yuhonas/free-exercise-db) dataset (MIT licensed), giving the app real content with 870+ exercises, muscle groups, equipment, and instructions.
- **Cascading deletes:** deleting a workout removes its exercises and sets. Deleting an exercise removes its sets. Prevents orphaned rows without relying on ON DELETE CASCADE.
- **Parameterized SQL:** every query uses `?` placeholders instead of string concatenation, preventing SQL injection.
- **Dev vs production separation:** Flask's debug server for local work, Gunicorn in production. Database initialization is idempotent (`CREATE TABLE IF NOT EXISTS` and a row count check on the library) so startup is safe on cold boot or redeploy.

## Running Locally

Requires Python 3.11 or newer.

```bash
# Clone the repo
git clone https://github.com/NeonDireWolf/workout-tracker.git
cd workout-tracker

# Set up a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start the Flask development server
flask --app app run --debug
```

The app will be available at http://127.0.0.1:5000.

## Known Limitations

- SQLite database resets on each Render redeploy. Would migrate to PostgreSQL for a production app.
- No user accounts yet. Single-user app.
- No workout editing after creation, only adding or deleting.
- Styling is minimal. Functional over polished.

## Future Work

- User authentication
- Progression tracking (volume, 1RM estimates over time)
- Workout templates
- Mobile-first redesign
- PostgreSQL migration
