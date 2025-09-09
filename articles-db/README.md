# Academic Article Management System

## Project Summary

This project is a command-line tool for managing and searching a bibliographic database using MongoDB. It allows users to load a JSON dataset of academic articles, create text indexes for efficient searching, and interactively search for articles, authors, and venues. Users can also add new articles and view detailed information about articles and their references.

## Problem Description

The goal is to build a database-backed application that enables users to:
- Load a JSON file of academic articles into MongoDB and create text indexes.
- Search for articles using one or more keywords, matching across multiple fields (title, authors, abstract, venue, year) with AND semantics.
- Search for authors by keyword and view their publication details.
- List the top venues based on the number of references to articles published in those venues.
- Add new articles with unique IDs, handling duplicate ID errors.
- View detailed information about articles, including references and citation counts.
- Ensure all data processing is performed in MongoDB, not in application code.

## Assumptions

- The MongoDB server is already running and accessible at the provided port.
- The user provides the JSON file name and MongoDB port number as command-line arguments when loading data.
- Article IDs must be unique; duplicate IDs are rejected.
- Keywords are alphanumeric strings without spaces or special characters.
- Partial matches are not returned; only whole-word matches are considered.
- The `year` field is stored as a string to avoid type conflicts in searches and indexing.
- Venues with empty names or no references are excluded from top venue results.
- All searches are case-insensitive and use text indexes for efficiency.
- The UI is text-based and runs in the terminal.

## How to Run

**Step 1: Load the JSON data into MongoDB and create indexes**

```sh
python3 load_json.py OneSampleJson.json <port_number>
```
Replace `<port_number>` with the port your MongoDB server is running on.

**Step 2: Start the main program**

```sh
python3 main.py
```
You will be prompted to enter the MongoDB port number.

## File Descriptions

- **main.py**: Main program for user interaction. Provides options to search articles/authors, list venues, add articles, and view details.
- **load_json.py**: Loads the JSON dataset into MongoDB, converts the `year` field to string, and creates text indexes for efficient searching.
- **OneSampleJson.json**: Sample JSON data file containing academic articles with fields such as id, title, authors, abstract, venue, year, references, and citation count.

---

Developers: Lyndon Hallett, Khoi Le, Justin Robertson