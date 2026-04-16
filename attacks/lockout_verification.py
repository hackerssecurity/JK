import requests

from helper import get_csrf

BASE_URL = 'http://127.0.0.1:5000'
USERNAME = 'demo_user'
CORRECT_PASSWORD = 'StrongPass123!'


def main():
    s = requests.Session()
    csrf_token = get_csrf(s, f'{BASE_URL}/login')
    payload = {
        'csrf_token': csrf_token,
        'username_or_email': USERNAME,
        'password': CORRECT_PASSWORD,
    }
    response = s.post(f'{BASE_URL}/login', data=payload, timeout=10, allow_redirects=True)

    print(f'Status code: {response.status_code}')
    if 'Account is locked' in response.text or 'temporarily locked' in response.text:
        print('Correct password was rejected because account is currently locked. This is expected.')
    elif 'Welcome' in response.text:
        print('Login succeeded. The lockout period may have expired already.')
    else:
        print('Unexpected response; inspect the output manually.')


if __name__ == '__main__':
    main()
