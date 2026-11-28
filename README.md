<div align="center">

# 🏥 Patient Records

**A Python command-line application for managing fictional patient records,  
evolving from procedural programming to OOP, database storage, and data analysis.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Stage](https://img.shields.io/badge/Stage%202-in%20progress-orange)
![Data](https://img.shields.io/badge/data-100%25%20fake-success)
![Dependencies](https://img.shields.io/badge/dependencies-none-lightgrey)
![Last commit](https://img.shields.io/github/last-commit/mohamed-haithem-eng/patient-records)

</div>

> ⚠️ **Data disclaimer:** This project is for learning purposes only. All patient
> records must be fictional. Never use real patient information in this repository.

## 📑 Table of contents

- [Why this project](#-why-this-project)
- [Project status](#-project-status)
- [Features](#-features)
- [Getting started](#-getting-started)
- [Example session](#-example-session)
- [Project structure](#-project-structure)
- [Data and privacy](#-data-and-privacy)
- [Tests](#-tests)
- [Roadmap](#-roadmap)
- [About](#-about)

## 🎯 Why this project

Patient Records is a hands-on Python learning project built around one evolving
application rather than separate, disconnected exercises.

The project applies programming fundamentals, object-oriented programming,
data persistence, and validation to a practical record-management scenario.
The next stages will introduce SQLite and basic data analysis using generated
fictional records.

Earlier versions are kept in the repository to make the development process
and progress visible.

## 🚦 Project status

| Stage | Focus | State |
|---|---|---|
| 1. Procedural CLI (`v1/`) | Functions, dictionaries, input validation, JSON persistence | ✅ Completed |
| 2. OOP application (`v2/`) | `Patient` class, registry, menu, JSON persistence | 🔨 In progress |
| 3. Database storage | SQLite integration and database operations | 📋 Planned |
| 4. Data analysis | CSV export and analysis of generated fictional records | 📋 Planned |

## ✨ Features

**🖥️ v1: Procedural command-line application**
- ➕ Add, 🔍 search, 🗑️ delete, and 📋 list patient records
- 🛡️ Basic input validation, including age limits from 1 to 120
- 💾 Save records to `patients.json` and load them when the application starts
- Handles missing, empty, and corrupted JSON files

**🧱 v2: Object-oriented application (in progress)**
- `Patient` class to represent an individual patient
- `to_dict()` and `from_dict()` for converting between objects and dictionaries
- Initial `PatientRegistry` implementation for managing patient records
- Menu-based CLI for adding, showing, searching, and deleting records
- JSON persistence with checks when loading stored records
- Input validation for the main patient fields

The v2 implementation is still being developed and has not yet been covered
by an automated test suite.

## 🚀 Getting started

### Requirements

- Python 3.10 or later
- No external packages are currently required

### Clone the repository

```bash
git clone https://github.com/mohamed-haithem-eng/patient-records.git
cd patient-records
```

### Run v2 (current version)

```bash
python v2/app.py
```

### Run v1 (previous version)

```bash
python v1/cli.py
```

> 💡 The application creates or reads `patients.json` in the current working
> directory. This file is excluded from Git so local runtime data is not
> committed to the repository.

## 🧪 Example session

The following is an example of the v2 menu:

```text
1 - add
2 - show
3 - search
4 - delete
5 - exit

=====> Enter num:
```

## 🗂️ Project structure

```text
patient-records/
├── v1/
│   ├── cli.py         # Menu and user interaction
│   └── patients.py    # Patient operations and JSON persistence
├── v2/
│   ├── app.py         # Menu and application flow
│   └── patients.py    # Patient model, registry, and JSON persistence
├── .gitignore
└── README.md
```

## 🔒 Data and privacy

This is an educational project, not a clinical system.

- Use fictional or generated records only.
- Do not add real patient names, diagnoses, contact details, or identifiers.
- Local `patients.json` files are excluded from version control.

## ✅ Tests

An automated test suite has not been added yet. Testing the application and
covering validation, registry operations, and data persistence are part of the
next development steps.

## 🗺️ Roadmap

- [x] Build the initial command-line application in `v1/`
- [x] Add JSON-based data persistence
- [x] Introduce the `Patient` class and object serialization
- [x] Create the initial `PatientRegistry` and v2 menu structure
- [ ] Complete and verify v2 validation and registry behavior
- [ ] Add automated tests
- [ ] Replace JSON persistence with SQLite
- [ ] Add CSV export
- [ ] Perform basic data analysis and create visualizations using fictional data

## 👤 About

A personal learning project by **Mohamed**, focused on building practical
Python skills through application development, database fundamentals, and
data analysis.

The goal is to keep improving one project step by step while maintaining
clear, safe, and reproducible development practices.
