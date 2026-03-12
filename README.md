# E-voting-App


# COLLABORATORS
1. GARETH NEVILLE KISUZE S23B23/029
2. OGWANG ANDREW S23B23/050
3. KATENDE DERRICK ELVAN S23B23/024
4. BUWEMBO DENZEL DAVID S23B23/074
5. NZIRIGA ISAAC NICKSON S23B23/046
6. MUTUMBA BENJAMIN S23B23/010
# E-Voting System – Refactored Version

## Overview

This project is a refactored version of the original E-Voting console application.
The initial system was implemented in a single monolithic Python file. To improve maintainability, readability, and scalability, the application was reorganized into a modular layered architecture.

The refactoring preserves all existing functionality while improving the overall structure of the codebase.

---

## Project Structure

```
E-voting-App/
│
├── data/
│   └── storage.py
│
├── utils/
│   ├── constants.py
│   └── helpers.py
│
├── ui/
│   └── admin_ui.py
│
├── models/
│
├── services/
│
├── e_voting_console_app.py
├── evoting_data.json
└── README.md
```

---

## Description of Modules

### utils

Contains reusable helper functions and system constants used across the application.

* **constants.py** – stores system rules such as age limits and required education levels.
* **helpers.py** – provides utility functions such as screen clearing, password hashing, ID generation, and input helpers.

---

### data

Handles system persistence and storage.

* **storage.py** manages saving and loading application data from the JSON file.

---

### ui

Contains user interface logic.

* **admin_ui.py** implements the Admin Dashboard and related menu interactions.

---

### models

Reserved for system entities using object-oriented design (for example User, Candidate, or Voter classes).

---

### services

Reserved for business logic that connects the user interface layer with the data layer.

---

### main application

`e_voting_console_app.py` acts as the **main entry point** of the system.
It coordinates the modules and controls the overall program flow.

---

## Refactoring Improvements

The following software engineering principles were applied during the refactoring process:

* Modular Design
* Separation of Concerns
* Object-Oriented Design
* Improved Code Maintainability
* Better Project Organization

The refactored system keeps the same functionality as the original version but is easier to maintain, extend, and debug.

---

## Running the Application

Navigate to the project folder and run the following command:

```
python e_voting_console_app.py
```

The system will launch the console interface for the E-Voting application.

