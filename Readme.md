# GitHub Repository Analyzer

#### Description:
GitHub Repository Analyzer is a command-line Python application that uses the GitHub REST API to analyze a GitHub user's public profile and repositories.

The user enters a GitHub username, and the program retrieves their profile information and public repositories. It then displays useful statistics such as their followers, public repositories, most-starred repository, most-forked repository, and the programming languages used across their repositories.

## What is this project?
This project was built to practice working with external APIs and processing real-world data using Python.

The application allows users to:

Search for a GitHub user by username.
View their profile information.
View their public repositories.
See the number of stars and forks for each repository.
Find their most-starred repository.
Find their most-forked repository.
See which programming languages they use and how many repositories use each language.

The project is entirely command-line based and does not require a graphical interface.

## How to run it
1. Clone the repository
git clone https://github.com/your-username/github-analyzer.git
2. Navigate into the project directory
cd github-analyzer
3. Install the required dependency

The only external package required is requests.

pip install requests
4. Run the program
python project.py
5. Use the application

Choose option 1 and enter a GitHub username when prompted.

## Files explained
project.py

This is the main program file. It contains all the functions responsible for running the application, communicating with the GitHub API, displaying information, and analyzing repositories.

Some of the main functions include:

get_user() — retrieves GitHub user information.
get_repositories() — retrieves the user's public repositories.
display_user() — displays profile information.
display_repositories() — displays repository information.
find_most_starred() — finds the repository with the most stars.
find_most_forked() — finds the repository with the most forks.
count_languages() — counts the programming languages used across repositories.
main() — controls the main program loop.
requirements.txt

Contains the external dependency required by the project:

requests

## Design decisions
I decided to build the project as a command-line application to keep the focus on Python, API communication, and data processing rather than spending time building a graphical interface.

The program was separated into multiple functions so that each function has a specific responsibility. For example, API requests are handled separately from displaying information and analyzing repository data.

## What I learned building this
Building this project helped me understand how Python applications can communicate with external APIs and work with real-world data.

I learned how to:

Make HTTP requests using the requests library.
Work with REST APIs.
Process JSON responses.
Access data stored inside dictionaries and lists.
Write functions that each perform a specific task.
Use max() with a custom key to find values in a collection.
Loop through API data and calculate statistics.
Handle cases where a GitHub user does not exist.
Handle repositories that do not have a programming language listed.
Structure a command-line Python application.
Manage external Python dependencies.
Work with Git and GitHub while developing a project.