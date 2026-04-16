import requests

from helper import get_csrf

BASE_URL = 'http://127.0.0.1:5000'
USERNAME = 'demo_user'
WRONG_PASSWORDS = ['bad1', 'bad2', 'bad3', 'bad4', 'bad5', 'bad6']


def main():
    s = requests.Session()

    for attempt, password in enumerate(WRONG_PASSWORDS, start=1):
        csrf_token = get_csrf(s, f'{BASE_URL}/login')
        payload = {
            'csrf_token': csrf_token,
            'username_or_email': USERNAME,
            'password': password,
        }
        response = s.post(f'{BASE_URL}/login', data=payload, timeout=10)
        print(f'Attempt {attempt}: status={response.status_code}')

        if 'Account is locked' in response.text or 'temporarily locked' in response.text:
            print('Lockout triggered. Brute-force defense is working.')
            break
        elif 'Invalid credentials' in response.text:
            print('Login failed as expected.')
        else:
            print('Unexpected response; inspect HTML manually.')


if __name__ == '__main__':
    main()
