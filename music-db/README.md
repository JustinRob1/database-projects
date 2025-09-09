# Music Database Management System

## Project Summary

This project implements a command-line music management system using Python and SQLite. Users and artists can interact with a music database to perform actions such as searching for songs, managing playlists, tracking listening sessions, and adding new songs. The system supports user authentication, session management, and provides paginated search results for better usability.

## Problem Description

The goal is to design and implement a database-backed application that allows users to:
- Sign up and log in as either a user or an artist (with possible overlap).
- Search for songs, playlists, and artists using keywords.
- Listen to songs and track listening history in sessions.
- Create and manage playlists.
- As an artist, add new songs and view top fans and playlists.
- Ensure data integrity and handle edge cases such as duplicate IDs, case-insensitive searches, and unique constraints.

## Assumptions

- Usernames and artist IDs are unique and case-insensitive.
- Passwords are not encrypted.
- The same ID can exist in both user and artist tables.
- Only one active session per user at a time.
- Keywords for search are separated by spaces and are case-insensitive.
- The database file (`mp1.db`) and schema/data scripts are in the same directory as the Python script.
- The user provides the database filename as a command-line argument.
- The UI is text-based and runs in the terminal.

## How to Run

To start the program, use the following command in your terminal:

```sh
python3 main.py mp1.db
```

Replace `mp1.db` with the path to your SQLite database file if different.

## File Descriptions

- **main.py**: Main Python source code for the project. Contains all logic for user/artist interaction, authentication, session management, and database operations.
- **mp1.db**: SQLite database file containing all tables and data for the application.
- **prj-tables.sql**: SQL script to create the required database schema (tables, constraints, etc.).
- **proj-data.sql**: SQL script to populate the database with sample data for testing and demonstration.

---

Developers: Lyndon Hallett, Khoi Le, Justin Robertson