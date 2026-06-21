# Personal Progress Tracker

A CLI-based Personal Progress Tracker built in Python that logs your daily tasks and calculates your completion rates over time. Set up your routine tasks, log your progress every night, and see how well you've been performing by checking your progress statistics.

> Final project for [CS50P – Introduction to Programming with Python](https://cs50.harvard.edu/python/)

---

## Why I Created This Program

So, I have a habit of logging whether I completed some task or not every single day. But, I was tired of logging it in my phone's notes app and thought that there can be a better way where I can customize my own daily routine and log them easily. So, I decided to make this program as it will make a part of my life easier.

---

## Features

- **Task management** – Add and remove tasks, each assigned to a custom category
- **Nightly logging** – Check off which tasks you completed each day (once per day)
- **Progress statistics** – View completion rates broken down by category, an overall rate, and a daily average
- **CSV-based storage** – All data is stored locally in `.csv` files; no database required

---

## Demo

YouTube: [CS50P Final Project | Personal Progress Tracker | Urvish Yadav](https://www.youtube.com/watch?v=Y0VmnChOabc)

---

## Usage

Run the application:

```bash
python project.py
```

You will be presented with a menu:

```
--- Personal Progress Tracker ---

1. View all tasks
2. Add a new task
3. Remove an existing task
4. Nightly log
5. View progress
0. Exit
```

### Viewing all tasks

Select option `1` to display a clean breakdown of all your active tasks alongside their assigned categories.\
At first, this will simply display `No task found!` since the list starts out empty. Once you add tasks, they will all show up here.

Example:

```
1. Get 7-8 hours of sleep (Health)
2. Meditate for 10-15 minutes (Wellbeing)
3. Read 5-10 pages (Growth)
4. Solve 1-2 leetcode problems (Growth)
5. Study or project work (Growth)
6. Complete gym workout (Health)
7. Eat healthily and hydrate (Health)
8. Perform skincare twice (Wellbeing)
9. Brush teeth twice (Wellbeing)
```

### Adding a task

Select option `2`, then enter a task name and a category (e.g. Task: `Read 5-10 pages`, Category: `Growth`).\
When you add your very first task, the program will automatically create a `tasks.csv` file to store your tasks. Any other task you add will be stored inside that file.

### Removing a task

Select option `3` to remove a task from your routine. The app will display your current tasks listed alongside their corresponding numbers. Simply type the number of the task you want to delete, and it will be permanently removed from your tasks.csv file.

### Nightly log

Select option `4` each night. You will be asked `y/n` for each task. The log can only be submitted once per day to prevent duplication of data.\
When you complete a nightly log for the very first time, the program will automatically create a `progress.csv` file. All future logs will be stored inside that file.

### Viewing progress

Select option `5` to see your completion rates:

```
+============+===================+
| Health     | 44.4%             |
+------------+-------------------+
| Wellbeing  | 48.1%             |
+------------+-------------------+
| Growth     | 35.2%             |
+------------+-------------------+
Overall Completion Rate: 42.6%
On average, you are doing 3.83 tasks/day
```

---

## Project Structure

```
project.py          # Main application
test_project.py     # Pytest unit tests
requirements.txt    # Dependencies
tasks.csv           # Auto-generated: your task list
progress.csv        # Auto-generated: your daily logs
```

---

## Installing Dependencies

```bash
pip install -r requirements.txt
```

---

## Running Tests

```bash
pytest test_project.py
```

It covers the three core statistics functions: `category_completion_rate`, `overall_completion_rate`, and `daily_average`.

---

## Design Decisions

- One of the first problems I had to solve was deciding how to store tasks and progress logs. I did not want to use an external database. During CS50P, we worked with CSV files, so I decided to use them for storage. They are easy to read, and more than enough for the amount of data this program generates.

- Another thing I had to think about was duplicate logging. If users were allowed to submit multiple logs on the same day, the statistics would become inaccurate. To solve this, I restricted the program to one log per day by checking the current date before saving a new entry.

- While working on the above feature, I also thought about allowing users to add logs for missed days. However, implementing that would have made the project more complicated than I wanted it to be. Since my main goal was to create a simple and reliable tracker, I decided to leave that feature out for now.

- I also spent some time thinking about how progress should be displayed. At first, I considered showing completion rates for individual tasks, but that quickly became messy when there were many tasks. Instead, I introduced custom categories and focused on three statistics: category completion rate, overall completion rate, and daily average.

- The category completion rate helps identify areas where I am being inconsistent. For example, I might be doing well with health-related tasks but falling behind in personal growth. The overall completion rate shows how consistent I have been, while the daily average shows how many tasks I usually complete each day.
