import pytest
from github_analyzer  import find_most_starred, find_most_forked, count_languages

fake_repos = [
    {"name": "repo-a", "stargazers_count": 10, "forks_count": 5, "language": "Python"},
    {"name": "repo-b", "stargazers_count": 8, "forks_count": 4, "language": "C"},
    {"name": "repo-c", "stargazers_count": 6, "forks_count": 3, "language": "Python"}
]

def test_find_most_starred():
    result = find_most_starred(fake_repos)
    assert result["name"] == "repo-a"
    
def test_find_most_forked():
    result = find_most_forked(fake_repos)
    assert result["forks_count"] == 5
    
def test_count_languages():
    result = count_languages(fake_repos)
    assert result == {"Python": 2, "C": 1}