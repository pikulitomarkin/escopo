from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def pretty(r):
    print(r.status_code)
    try:
        print(r.json())
    except Exception:
        print(r.text)


def run():
    print('POST /users')
    r = client.post('/users', json={'username': 'alice', 'password': 'senha123'})
    pretty(r)

    print('\nPOST /auth/login')
    r = client.post('/auth/login', json={'username': 'alice', 'password': 'senha123'})
    pretty(r)
    token = None
    if r.status_code == 200:
        token = r.json().get('access_token')

    headers = {'Authorization': f'Bearer {token}'} if token else {}

    print('\nPOST /entry')
    r = client.post('/entry', json={'context': {'step': 'start'}}, headers=headers)
    pretty(r)

    print('\nGET /history/1')
    r = client.get('/history/1')
    pretty(r)


if __name__ == '__main__':
    run()
