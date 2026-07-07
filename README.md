# Flask Notes App

> Flask Notes App is a notes management web application built with Flask and SQLite. The application enables users to create, edit, delete, and search notes with a clean and responsive interface.

---

# Features

- Create new notes
- Edit existing notes
- Delete notes
- Search notes by title
- Store notes permanently using SQLite
- Responsive Bootstrap user interface
- Modern card-based layout
- Display total number of notes
- Success notifications for actions
- Form validation
- 404 error handling

---

# Tech Stack

### Backend

- Python 3
- Flask
- SQLite3

### Frontend

- HTML5
- CSS3
- Bootstrap 5
- Jinja2

---

# Project Structure

```text
Flask-Notes-App/
│── app.py
│── requirements.txt
│── README.md
│── LICENSE
│── .gitignore
│── database.db
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── add.html
│   └── edit.html
│
├── static/
│   └── style.css
│
└── assets/
    ├── home-page.svg
    ├── add-note.svg
    ├── edit-note.svg
    └── search-notes.svg
```

---

# Installation

## 1. Clone the repository

```bash
git clone https://github.com/Haseebzahid9/Flask-Notes-App.git
```

## 2. Open the project folder

```bash
cd Flask-Notes-App
```

## 3. Create a virtual environment

Windows

```bash
python -m venv venv
```

macOS / Linux

```bash
python3 -m venv venv
```

## 4. Activate the virtual environment

Windows

```bash
venv\Scripts\activate
```

macOS / Linux

```bash
source venv/bin/activate
```

## 5. Install dependencies

```bash
pip install -r requirements.txt
```

## 6. Run the application

```bash
python app.py
```

## 7. Open the application

Open a browser and navigate to:

```text
http://127.0.0.1:5000
```

---

# Screenshots

Home Page

![Home Page](assets/home-page.svg)

Add Note

![Add Note](assets/add-note.svg)

Edit Note

![Edit Note](assets/edit-note.svg)

Search Notes

![Search Notes](assets/search-notes.svg)

---

# How to Use

1. Open the application.
2. Click Add Note.
3. Enter a title and content.
4. Save the note.
5. View all notes on the home page.
6. Edit notes by selecting the Edit button.
7. Delete notes by selecting the Delete button.
8. Search notes using the search bar.

---

# Database Schema

### Table: notes

| Column     | Type                |
|------------|---------------------|
| id         | INTEGER PRIMARY KEY |
| title      | TEXT NOT NULL       |
| content    | TEXT NOT NULL       |
| created_at | TEXT                |

---

# Flask Routes

| Route        | Method      | Description            |
|--------------|-------------|------------------------|
| /            | GET         | Display all notes      |
| /add         | GET, POST   | Add a new note         |
| /edit/<id>   | GET, POST   | Edit an existing note  |
| /delete/<id> | POST        | Delete a note          |
| /search      | GET, POST   | Search notes by title  |

---

# Requirements

- Python 3.10+
- Flask
- SQLite3
- Bootstrap 5

---

# Future Improvements

- User authentication
- Login and registration
- Rich text editor
- Note categories
- Dark mode
- Image attachments
- File uploads
- Export notes as PDF
- Favorite notes
- Pin important notes
- REST API
- Cloud database support

---

# Learning Objectives

This project helps demonstrate:

- Flask routing
- CRUD operations
- SQLite database integration
- HTML form handling
- Bootstrap user interface development
- Jinja2 templating
- CSS styling
- Database queries
- Project organization
- Form validation

---

# Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a new branch.
3. Commit your changes.
4. Push your branch.
5. Open a pull request.

---

# License

This project is licensed under the MIT License.


# 👨‍💻 Author

**Haseeb Zahid**

Computer Science Student

GitHub: [https://github.com/Haseebzahid9](https://github.com/Haseebzahid9)

---

## ⭐ Support

If you found this project helpful, consider giving it a **⭐ Star** on GitHub.

---

### 💡 Tip for a Professional GitHub Repository

Also include these files alongside your code:

- `README.md`
- `LICENSE`
- `.gitignore`
- `requirements.txt`
- Screenshot files in `assets/`
- Clear commit history with meaningful messages
