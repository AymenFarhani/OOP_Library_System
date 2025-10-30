**1. Project Overview**
The Python OOP Book Management System is a CLI-based application that demonstrates object-oriented programming (OOP) concepts,
layered architecture, and database interaction with PostgreSQL using native SQL.

**Objectives:**
- Master Python OOP concepts (classes, inheritance, abstraction, encapsulation, polymorphism)
- Implement dependency injection
- Build a clean separation of concerns (Entities → Repositories → Services → CLI)
- Learn context-managed database connections and transaction handling
- 
**2. Project Architecture**
The project uses a 3-layer architecture:
app.py (CLI / Entry Point)
│
├── services/
│   └── book_service.py       # Business logic layer
│
├── repositories/
│   ├── base_repository.py    # Abstract repository interface
│   └── book_repository.py    # Concrete repository implementation
│
├── entities/
│   └── book.py               # Book entity (data model)
│
└── database/
    └── connection.py         # Context manager for PostgreSQL
    └── config.py             # Database config
    └── db_initializer.py     # Table creator

**3. Installation**

- Clone the repository:
git clone https://github.com/https://github.com/AymenFarhani/OOP_Library_System.git

cd OOP_Library_System
Install dependencies via 'pip install' command

CREATE DATABASE 'database_name';

Update the database.config.py file (with your credentials)

run the project