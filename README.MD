☕ Coffee Rating Application

📌 iProject Description

The Coffee Rating Application is a web-based voting system where users can vote for their favourite coffee. Every vote is stored in an SQLite database and the voting results update automatically without refreshing the webpage.

🚀 Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- Fetch API

✨ Features

1. Displays 5 different coffee options.
2. Allows users to vote for their favourite coffee.
3. Updates vote counts immediately.
4. Stores votes permanently in an SQLite database.
5. Sorts coffees by vote count.
6. Highlights the highest-voted coffee.
7. Supports repeated voting.
8. Returns HTTP 404 for invalid coffee IDs.

📂 Project Structure

CoffeeRatingApplication/
│
├── app.py
├── coffee.db
├── requirements.txt
├── README.md
│
└── templates/
    └── index.html

⚙️ Installation and Setup

Step 1: Install Python

Install Python on your computer if it is not already installed.

Step 2: Install Flask

pip install -r requirements.txt

Step 3: Run the Application

python app.py

Step 4: Open in Browser

Visit:

http://127.0.0.1:5000

🔗 API Endpoints

1. GET /items

Retrieves all coffee items and their vote counts.

2. POST /items/{id}/vote

Adds one vote to the selected coffee.

If the coffee ID does not exist, the server returns HTTP 404.

🗄️ Database

SQLite is used to store coffee information.

Table: items

Column| Description
id| Unique coffee ID
name| Coffee name
votes| Total votes

🧪 Testing

- Tested coffee listing.
- Tested voting functionality.
- Tested repeated voting.
- Tested vote persistence after refreshing.
- Tested highest-vote highlighting.
- Tested invalid coffee ID response.

🎯 Expected Outcome

A functional coffee voting application that stores votes in SQLite and displays updated rankings dynamically.

👩‍💻 Author

Coffee Rating Application – Internship Project