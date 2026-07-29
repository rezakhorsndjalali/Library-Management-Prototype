# Library Management Prototype

A Python and SQLite-based prototype for modeling a small library system.  
This project defines core library entities such as authors, books, members, staff, publishers, translators, genres, and rentals, and provides basic database operations through raw SQL.

> Important: despite the filename `orm1.py`, this project is not a full ORM. It is currently a lightweight educational prototype that mixes object modeling with direct SQLite queries.

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Data Models](#data-models)
- [Database](#database)
- [Requirements](#requirements)
- [Getting Started](#getting-started)
- [How to Run](#how-to-run)
- [Current Behavior](#current-behavior)
- [Implemented Operations](#implemented-operations)
- [Design Notes](#design-notes)
- [Known Issues](#known-issues)
- [Security Notice](#security-notice)
- [Suggested Improvements](#suggested-improvements)
- [Roadmap](#roadmap)
- [Who This Project Is For](#who-this-project-is-for)
- [License](#license)

---

## Overview

This project is an early-stage library management prototype written in Python. Its main goal is to model library-related entities and perform basic CRUD-like operations on a local SQLite database.

The code is centered around a single file, `Library Management Prototype.py`, which contains:

- model classes for library entities
- a `Library` class for data access
- direct SQL operations using `sqlite3`
- executable statements that run immediately when the file is executed

The class definitions are located near the beginning of `Library Management Prototype.py`, and the `Library` database methods appear in the second half of the file.

---

## Features

- Models common entities in a library domain
- Uses Python classes to represent records and relationships
- Connects to a local SQLite database
- Supports partial CRUD operations for several entities
- Demonstrates basic Python + SQLite integration
- Useful as a learning project for object modeling and database access

---

## Project Structure

```text
.
├── orm1.py
└── library.db   # expected SQLite database file

### Main file

- `Library Management Prototype.py`: contains all model definitions, database access methods, and some direct execution logic

---

## Data Models

The following models are defined in the project:

### Core user-related models

- `Roll` - user role or permission level
- `Staff` - library staff member
- `Member` - library member

### Book-related models

- `Author` - book author
- `Publisher` - publishing company
- `Genre` - book category or genre
- `Designer` - book or cover designer
- `Translator` - book translator
- `Source` - source or reference related to a book
- `Donor` - donor who donates a book
- `Book` - the main book entity

### Transaction model

- `Rent` - borrowing/rental transaction

### Manager class

- `Library` - container and database access layer

---

## Database

The project uses SQLite and expects a local database file named:

```text
library.db
```

The database connection is created directly in the code using Python's built-in `sqlite3` module.

### Important note

The script assumes that the required tables already exist in the database.  
If the schema is missing, running the script may fail.

This project does not currently include:

- a migration system
- a schema creation script
- automatic table creation

---

## Requirements

- Python 3.x
- SQLite (included with Python's standard `sqlite3` module)

No third-party packages are required.

---

## Getting Started

1. Clone or download the project.
2. Make sure Python 3 is installed.
3. Create the required SQLite database and tables manually.
4. Run the script.

Example:

```bash
python Library Management Prototype.py
```

---

## How to Run

Execute the main file directly:

```bash
python Library Management Prototype.py
```

If your environment uses `python3`, run:

```bash
python3 Library Management Prototype.py
```

---

## Current Behavior

The file does more than define classes. It also executes database operations at runtime.

Based on the executable statements near the end of the file, it currently perfor ms actions such as:

- creating and inserting an `Author`
- reading and printing all authors
- reading and printing all publishers
- deleting an author by ID

This means the file is not a passive module.  
Running or importing it may modify the contents of `library.db`.

---

## Implemented Operations

The `Library` class includes database methods for a subset of the models.

### Authors

Supported operations:

- get all authors
- insert author
- delete author
- update author

### Translators

Supported operations:

- get all translators
- insert translator

### Genres

Supported operations:

- get all genres
- insert genre
- update genre

### Sources

Supported operations:

- get all sources
- insert source
- update source

### Designers

Supported operations:

- get all designers
- insert designer
- update designer

### Publishers

Supported operations:

- get all publishers
- insert publisher
- update publisher

---

## Design Notes

This project appears to be intended as an ORM-like abstraction, but in its current form it is closer to a manually coded data access layer.

### What it does well

- introduces useful domain entities
- groups related logic into classes
- demonstrates direct database interaction
- provides a foundation for refactoring into a cleaner architecture

### What it is not yet

- a real ORM
- a production-ready persistence layer
- a complete library management system

---

## Known Issues

The current implementation has several important problems that should be addressed before serious use.

### 1. Shared class attributes

Several classes define attributes at the class level rather than the instance level.  
This can cause state to be shared unexpectedly across all objects.

### 2. Missing constructors

Some classes do not define proper `__init__` methods.  
As a result, object creation is inconsistent and may fail when arguments are passed.

### 3. Object construction mismatches

Some models are instantiated with arguments even though their classes do not accept those arguments.  
This likely raises `TypeError` in some database read methods.

### 4. Inconsistent attribute naming

In `Publisher`, the constructor uses `adress` instead of `address`, while other code expects `address`.  
This can break reads and updates.

### 5. SQL table naming inconsistencies

Some methods refer to different table names for the same entity.  
This can lead to runtime errors and inconsistent behavior.

### 6. Incorrect update method definitions

One of the author update methods appears to target the wrong table, and method naming is inconsistent.

### 7. Broken SQL syntax

At least one publisher update statement appears incomplete and likely fails at runtime.

### 8. No connection management

Database connections are opened repeatedly and not safely managed with context managers.

### 9. No exception handling

The code does not handle database or runtime errors gracefully.

### 10. Execution at import/runtime

The script performs inserts, selects, prints, and deletes immediately, which makes it unsafe to import in other modules.

---

## Security Notice

The SQL queries are built using Python f-strings in multiple places.  
This approach is vulnerable to SQL injection and should not be used in real applications.

### Recommended fix

Use parameterized queries instead of string interpolation.

Unsafe style:

```python
sql = f"insert into authors(name,family) values('{author.name}','{author.family}')"
```

Safer style:

```python
sql = "INSERT INTO authors(name, family) VALUES(?, ?)"
cursor.execute(sql, (author.name, author.family))
```

---

## Suggested Improvements

To make the project cleaner, safer, and easier to maintain, consider the following changes:

### Code structure

- add proper `__init__` methods to all models
- replace class attributes with instance attributes where appropriate
- separate model definitions from database logic
- move executable test/demo code into a `main()` function
- guard execution with:

```python
if __name__ == "__main__":
    main()
```

### Database access

- use parameterized queries
- use `with sqlite3.connect(...) as conn` for safer connection handling
- add proper commits and rollbacks
- introduce error handling
- standardize table names
- fix broken SQL statements

### Project organization

- split models into separate files
- add a schema creation script
- add seed data support
- add tests
- document the expected database schema

### Long-term architecture

- replace raw SQL with a real ORM such as SQLAlchemy
- introduce repository/service layers
- create a CLI or API for managing records

---

## Roadmap

Possible next steps for the project:

- [ ] Fix constructors for all models
- [ ] Remove shared mutable class attributes
- [ ] Make all SQL queries parameterized
- [ ] Add schema setup SQL
- [ ] Separate models and database access into modules
- [ ] Add proper update/delete coverage for all entities
- [ ] Add unit tests
- [ ] Refactor into a cleaner ORM-style architecture

---

## Who This Project Is For

This project is a good fit for:

- students learning Python OOP
- beginners practicing SQLite integration
- developers exploring basic CRUD architecture
- anyone interested in refactoring a prototype into a cleaner system

It is not yet suitable for production use without major cleanup.

---

## License

No license is currently specified.

If you plan to publish this project, consider adding one of the following:

- MIT License
- Apache 2.0
- GPLv3

---

## Final Note

This repository is best understood as an educational prototype and a starting point for improvement.  
It already contains useful domain ideas, but it needs structural cleanup, safer SQL practices, and better separation of concerns before it can grow into a robust application.