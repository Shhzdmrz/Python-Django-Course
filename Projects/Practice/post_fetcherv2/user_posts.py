# Ask for a user id (1 to 10)
# GET /posts for that user from jsonplaceholder
# Print each post title, numbered
# Print how many posts the user has
# Bonus: GET /users/<id> and print their name first
# https://jsonplaceholder.typicode.com/posts?userId=2&id=14
import requests

BASE_URL = 'https://jsonplaceholder.typicode.com'
POSTS = '/posts'
USERS = '/users'

def get_api(url, param = ''):
    try:
        res = requests.get(url, params=param, timeout=10)
        res.raise_for_status()
        return res.json()
    except Exception as ex:
        print('Some error occured. ', ex)

    return None

def get_user(userid):
    users_url = f'{BASE_URL + USERS}/{userid}'

    user = get_api(users_url)
    if(user is None):
        print('No user found.')

    print(f'Posts by {user['name']}')

def get_posts(userid):
    posts_url = BASE_URL + POSTS

    posts = get_api(posts_url, f"userId={userid}")
    if(posts is None):
        print('No posts found.')

    for index, post in enumerate(posts, 1):
        print(f'{index}. {post['title']}')
    
    print(f'Total: {len(posts)} posts')

def get_user_posts(userid):
    get_user(userid)
    get_posts(userid)

def main():
    user_input = 0
    while(True):
        val = input("Enter user id between 1 - 10 or q to exit. ")
        try:
            if(val == 'q'):
                break

            user_input = int(val)
            if(user_input >= 1 and user_input <= 10):
                get_user_posts(user_input)
            else:
                print('You entered out of range user id.')
        except Exception as ex:
            print('Invalid value.', ex)

main()
