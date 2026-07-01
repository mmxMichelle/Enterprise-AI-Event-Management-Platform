# Day 00 - Project Initialization

**Date:** 2026-06-25

## Objective

Set up the project repository and development environment for the Enterprise AI Event Management Platform.

Today's goal was **not** to build any AI functionality, but to establish a clean engineering workflow before writing code.

---

## What I Learned

### 1. Git Workflow

A typical software engineering workflow is:

GitHub Repository

↓

Clone to Local Machine

↓

Develop Locally

↓

Commit Changes

↓

Push Back to GitHub

Rather than editing files directly on GitHub.

---

### 2. Git Tracks Files, Not Empty Directories

I learned that Git does **not** track empty folders.

To make project directories appear on GitHub, they must contain at least one tracked file (for example, `README.md` or `.gitkeep`).

---

### 3. Importance of Project Structure

Before writing any code, a real software project should already have an organised structure for:

* backend
* documentation
* learning notes
* interview notes
* screenshots

Keeping the project organised from the beginning makes future development much easier.

---

## Tasks Completed

* Created GitHub repository
* Updated repository description
* Cloned repository locally
* Created initial project structure
* Added README.md
* Added .gitignore
* Learned the basic Git workflow
* Made the first Git commit

---

## Problems Encountered

### Empty folders were not visible on GitHub

Reason:

Git only tracks files, not empty directories.

Solution:

Create at least one file inside each directory.

---

## Interview Notes

### Possible Interview Questions

**Q1. Why do we use Git instead of only GitHub?**

Git is the version control system used locally, while GitHub is a remote hosting platform for Git repositories.

---

**Q2. Why doesn't Git track empty folders?**

Because Git stores file trees rather than directory objects.

Only files are version controlled.

---

## Reflection

Today I did not write any Django code.

Instead, I established the engineering foundation for the project.

Although it seems simple, setting up version control, repository structure, and documentation is part of real software engineering practice.

---

## Next Step

Day 01

Understanding how the Web works:

Browser → HTTP Request → Django → HTTP Response
