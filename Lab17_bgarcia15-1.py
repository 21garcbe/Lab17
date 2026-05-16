"""Lab 17: Refactoring Hacker News API Script

Refactors the hn_submissions.py script from chapter 17
to handle articles with no comments by using a try-except block.

Now the script prints a summary of all the articles on the front page
of hacker news by making a series of API calls AND correctly handles
articles that are on the front page but missing comments

"""


from operator import itemgetter

import requests

url = "https://hacker-news.firebaseio.com/v0/topstories.json"
r = requests.get(url)
print(f"Status code: {r.status_code}")

#process information about each submission
submission_ids = r.json()
submission_dicts = []
for submission_id in submission_ids[:30]:
    #Make a new API call for each submission
    url = f"https://hacker-news.firebaseio.com/v0/item/{submission_id}.json"
    r = requests.get(url)
    print(f"id: {submission_id}\tstatus: {r.status_code}")
    response_dict = r.json()

    #Try Except block for missing 'descendants' key (zero comment articles)
    try:
        comments = response_dict['descendants']
    except KeyError:
        comments = 0
   

    #Build a dicitonary for each article
    submission_dict = {
        'title': response_dict['title'],
        'hn_link': f"https://news.ycombinator.com/item?id={submission_id}",
        'comments': comments,
    }
    submission_dicts.append(submission_dict)


submission_dicts = sorted(submission_dicts, key=itemgetter('comments'),
                            reverse=True)
for submission_dict in submission_dicts:
    print(f"\nTitle: {submission_dict['title']}")
    print(f"Discussion link: {submission_dict['hn_link']}")
    print(f"Comments: {submission_dict['comments']}")