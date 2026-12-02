# InternConnect



### Connecting Students with Opportunities



InternConnect is a web-based Internship Management System developed using Python and Django. It helps students explore internship opportunities, submit applications, and manage their profiles. Administrators can manage students, companies, internships, skills, and applications.



## Technologies Used



- Python

- Django

- HTML

- CSS

- JavaScript

- SQLite

- Git

- GitHub



## Main Features



### Student Features

- Student registration and login.

- Student dashboard and profile management.

- Browse available internships.

- Apply for internships.

- Upload, view, and download resumes.

- View submitted applications.



### Administrator Features

- Admin dashboard.

- Manage student records.

- Add, edit, and delete companies.

- Add, edit, and delete internships.

- Manage skills.

- View and manage internship applications.



## Database Design



InternConnect contains six main custom database tables:



1. **Users** - Stores student profile information.

2. **Company** - Stores company details.

3. **Internship** - Stores internship opportunities.

4. **Skill** - Stores available skills.

5. **Application** - Stores student internship applications.

6. **ApplicationSkill** - Connects applications with skills using a many-to-many relationship.



The project uses SQLite as its database.



## Installation and Setup



### 1. Clone the repository



```bash

git clone https://github.com/naina-3/InternConnect.git

cd InternConnect

```



### 2. Create a virtual environment



```bash

python -m venv venv

```



### 3. Activate the virtual environment



```powershell

.\venv\Scripts\Activate

```



### 4. Install Django and Pillow



```bash

pip install django pillow

```



### 5. Apply database migrations



```bash

python manage.py migrate

```



### 6. Run the development server



```bash

python manage.py runserver

```



Open http://127.0.0.1:8000/ in your browser.



## GitHub Repository



Project source code:



https://github.com/naina-3/InternConnect



## Developer



**Project:** InternConnect



**Project Type:** Internship Management System



**Framework:** Django



**Database:** SQLite



