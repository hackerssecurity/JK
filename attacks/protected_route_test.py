import requests

BASE_URL = 'http://127.0.0.1:5000'


def main():
    s = requests.Session()
    response = s.get(f'{BASE_URL}/dashboard', timeout=10, allow_redirects=True)

    print(f'Status code: {response.status_code}')
    final_url = response.url
    print(f'Final URL: {final_url}')

    if final_url.endswith('/login') or 'Sign In' in response.text:
        print('Protected route access was denied without authentication. Defense is working.')
    else:
        print('Unexpected behavior. Verify the route protection manually.')


if __name__ == '__main__':
    main()
