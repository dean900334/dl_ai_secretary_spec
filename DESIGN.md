AI Secretary Web Application - System Design

## Introduction
 This project implements a web-based AI Secretary / Personal Assistant system.  
 The system allows users to register and log in, manage TODO tasks, and record personal expenses.
 The goal of this project is to build a full-stack web application with a clear architecture and modular design so that additional AI features can be integrated later.

## System Architecture
Frontend (React + Material UI)
        |
     REST API
        |
Backend (Flask)
        |
     SQLite Database


## Frontend:
Responsible for user interaction and UI rendering.
UI should be clean and simple.
- React
- Material UI (MUI)
- React Router
- Axios

## Backend:
Handles API requests, authentication, and database operations.
- Python
- Flask
- Flask-CORS
- RESTful API design

## Database:
Stores user information, TODO items, and expense records.
-SQLite

## 1. User Authentication
Users must register and log in before using the system.
functions:
- User registration
- User login
- User logout

## 2. TODO management
Users can manage their personal tasks.
functions:
- Create TODO
- View TODO list
- Update TODO
- Delete TODO

## 3. Expense Tracking
 Users can record their personal expenses.
 functions:
- Add expense record
- View expense records
- Update expense
- Delete expense

 Categories may include:

- Food
- Transportation
- Entertainment
- Study
- Other

## Extension Features

### 1. Expense Analysis

To provide better financial insights, the system includes a chart
visualization feature on the expenses page.

The chart summarizes expenses by category and displays the
distribution using a pie chart. This allows users to quickly
understand their spending patterns.
Implementation details for expense analysis:

-Chart functionality
Display a chart that summarizes expenses by category.

-Chart type
Use a simple pie chart to show the distribution of expenses.

-Data source
Fetch expense data from the existing API endpoint

Aggregate the data on the frontend to calculate totals per category.

-UI integration
Add the simple chart to the expenses page

Do not break existing expense CRUD functionality.
Only modify necessary frontend files.
Keep the UI simple and consistent with the current design