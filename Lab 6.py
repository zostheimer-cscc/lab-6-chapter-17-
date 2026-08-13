"""
Program Name: Refeactor hacker news API
 
Author: Zachary Ostheimer
 
Purpose: This program prints the top Hacker News articles and their comment counts
 
Starter Code: Based on hn_submissions.py from Chapter 17 Python Crash Course 
 
Date: 05/24/2026
"""
 
import requests
 
 
def get_top_stories(count: int) -> list:
    #returns a list of the top story id numbers
    url = "https://hacker-news.firebaseio.com/v0/topstories.json"
    response = requests.get(url)
    print(f"Status code: {response.status_code}")
 
    story_ids = response.json()
    return story_ids[:count]
 
 
def get_story_details(story_id: int) -> dict:
    #returns the detail dictionary for one story
    url = f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json"
    response = requests.get(url)
    return response.json()
 
 
def build_submissions(story_ids: list) -> list:
    #builds a list of submission dictionaries from story ids
    submissions = []
 
    for story_id in story_ids:
        response_dict = get_story_details(story_id)
 
        try:
            comments = response_dict['descendants']
            #some articles have no comments and lack this key
 
        except KeyError:
            comments = 0
            #missing key means zero comments
 
        submission = {
            'title': response_dict.get('title', 'No Title'),
            'comments': comments,
        }
        submissions.append(submission)
 
    return submissions
 
 
def print_submissions(submissions: list) -> None:
    #prints each submission title and comment count
    for submission in submissions:
        print(f"\nTitle: {submission['title']}")
        print(f"Comments: {submission['comments']}")
 
 
def main() -> None:
    #runs the program from start to finish
    story_ids = get_top_stories(30)
    submissions = build_submissions(story_ids)
    print_submissions(submissions)
 
 
if __name__ == "__main__":
    main()
 