import requests

from helper import get_csrf

BASE_URL = 'http://127.0.0.1:5000'
USERNAME = 'demo_user'
PASSWORD = 'StrongPass123!'


def main():
    s = requests.Session()
    csrf_token = get_csrf(s, f'{BASE_URL}/login')
    payload = {
        'csrf_token': csrf_token,
        'username_or_email': USERNAME,
        'password': PASSWORD,
    }
    response = s.post(f'{BASE_URL}/login', data=payload, timeout=10, allow_redirects=False)

    set_cookie = response.headers.get('Set-Cookie', '')
    print('Set-Cookie header:\n')
    print(set_cookie or '[No Set-Cookie header found]')
    print('\nChecks:')
    print(f'HttpOnly present: {"HttpOnly" in set_cookie}')
    print(f'SameSite present: {"SameSite" in set_cookie}')
    print(f'Secure present: {"Secure" in set_cookie}')
    print('\nNote: Secure may be False in local HTTP mode and should be True in production over HTTPS.')


if __name__ == '__main__':
    main()
