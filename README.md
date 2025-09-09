# Database Projects

This repository contains two database-driven application projects. Each project demonstrates the design and implementation of a command-line management system using a different database technology and domain.

## Projects

### 1. Academic Article Management System (`articles-db`)

A command-line tool for managing and searching a bibliographic database using MongoDB. Features include:
- Loading academic articles from a JSON file into MongoDB.
- Creating text indexes for efficient searching.
- Searching for articles, authors, and venues using keywords.
- Viewing detailed article information, including references and citation counts.
- Adding new articles with unique IDs.
- All data processing is performed in MongoDB.

### 2. Music Database Management System (`music-db`)

A command-line music management system built with Python and SQLite. Features include:
- User and artist authentication and session management.
- Searching for songs, playlists, and artists.
- Listening to songs and tracking listening history.
- Creating and managing playlists.
- Artists can add new songs and view top fans/playlists.
- Data integrity and edge case handling (e.g., duplicate IDs, case-insensitive searches).

## Purpose

These projects showcase practical skills in database schema design, data loading, indexing, and building interactive terminal-based applications. They highlight the use of both relational (SQLite) and NoSQL (MongoDB) databases for real-world data management scenarios.
