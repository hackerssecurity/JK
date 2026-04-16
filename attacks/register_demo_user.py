import requests

from helper import get_csrf

BASE_URL = 'http://127.0.0.1:5000'
USER = {
    'username': 'demo_user',
    'email': 'demo@example.com',
    'password': 'StrongPass123!'
}


def main():
    s = requests.Session()
    csrf_token = get_csrf(s, f'{BASE_URL}/register')
    payload = {
        'csrf_token': csrf_token,
        'username': USER['username'],
        'email': USER['email'],
        'password': USER['password'],
        'confirm_password': USER['password'],
    }
    response = s.post(f'{BASE_URL}/register', data=payload, timeout=10, allow_redirects=True)

    print(f'Status code: {response.status_code}')
    if 'Registration successful' in response.text:
        print('Demo user created successfully.')
    elif 'already exists' in response.text:
        print('Demo user already exists. No problem.')
    else:
        print('Unexpected response. Check the app output manually.')


if __name__ == '__main__':
    main()
