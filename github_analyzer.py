import requests

def main():
    while True:
        show_menu()
        choice = get_choice()
        handle_choice(choice)
        
        
def show_menu():
    print("GITHUB REPOSITORY ANALYZER")
    print("1. Analyze Github User")
    print("2. Exit")
    
    
def get_choice():
    choice = input("Choose an option: ")
    return choice

def handle_choice(choice):
    if choice == '1':
        username = input("Username: ")
        user_data = get_user(username)
        if "message" in user_data:
            print("Github User Not found.")
            return
        display_user(user_data)
        repos = get_repositories(username)
        if not repos:
            print("No public repositories")
            return
        display_repositories(repos)
        print("=" * 32)
        print("     ANALYSIS")
        print("=" * 32)
        most_starred = find_most_starred(repos)
        print(f"Most starred: {most_starred['name']} with {most_starred['stargazers_count']} stars")
        most_forked = find_most_forked(repos)
        print(f"Most forked: {most_forked['name']} with {most_forked['forks_count']} forks")
        languages = count_languages(repos)
        print("Languages used: ")
        for lang in languages:
            print(f" {lang}: {languages[lang]}")
        
        
    if choice == '2':
        print("Thank you for using Github Analyzer.")
        print("Goodbye")
        exit()
        
        
def get_user(username):
    url = f"https://api.github.com/users/{username}"
    response = requests.get(url)
    return response.json()

def display_user(user_data):
    print("=" * 32)
    print("     GITHUB USER PROFILE")
    print("=" * 32)
    print(f"Username: {user_data['login']} ")
    print(f"Name: {user_data['name']}")
    print(f"Followers: {user_data['followers']}")
    print(f"Following: {user_data['following']} ")
    print(f"Public Repos: {user_data['public_repos']}")
    print(f"Joined: {user_data['created_at'][0:10]}")
    
def get_repositories(username):
    url = f"https://api.github.com/users/{username}/repos"
    response = requests.get(url)
    return response.json()

def display_repositories(repos):
    print("=" * 32)
    print("     REPOSITORIES")
    print("=" * 32)
    for repo in repos:
        print(f"Name: {repo['name']}")
        print(f"Language: {repo['language']}")
        print(f"Stars: {repo['stargazers_count']}")
        print(f"Forks: {repo['forks_count']}")
        
def find_most_starred(repos):
    winner = max(repos, key=lambda repo: repo["stargazers_count"])
    return winner
def find_most_forked(repos):
    forked = max(repos, key=lambda repo: repo["forks_count"])
    return forked
def count_languages(repos):
    languages = {}
    for repo in repos:
        lang = repo["language"]
        if lang is None:
            continue
        if lang in languages:
            languages[lang] += 1
        else:
            languages[lang] = 1
    return languages
    
    
    
            
    

if __name__ == "__main__":
    main()