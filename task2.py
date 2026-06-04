import requests
import unittest
import os

TOKEN = os.getenv('YANDEX_DISK_TOKEN', 'YOUR_API_TOKEN_HERE')
CREATE_FOLDER_URL = 'https://cloud-api.yandex.net/v1/disk/resources'


class TestYandexDiskAPI(unittest.TestCase):
    def setUp(self):
        self.headers = {
            'Authorization': f'OAuth {TOKEN}',
            'Content-Type': 'application/json'
        }
        import time
        self.folder_name = f'test_folder_{int(time.time())}'

    def test_create_folder_success(self):
        params = {'path': self.folder_name}
        response = requests.put(CREATE_FOLDER_URL, headers=self.headers, params=params)
        self.assertEqual(response.status_code, 201)

    def test_create_folder_in_list(self):
        params = {'path': self.folder_name}
        requests.put(CREATE_FOLDER_URL, headers=self.headers, params=params)
        response = requests.get(CREATE_FOLDER_URL, headers=self.headers)
        self.assertEqual(response.status_code, 200)
        resources = response.json()
        names = [item['name'] for item in resources['_embedded']['items']]
        self.assertIn(self.folder_name, names)

    def test_create_folder_with_existing_name(self):
        params = {'path': self.folder_name}
        requests.put(CREATE_FOLDER_URL, headers=self.headers, params=params)
        response = requests.put(CREATE_FOLDER_URL, headers=self.headers, params=params)
        self.assertEqual(response.status_code, 409)

    def test_create_folder_with_invalid_token(self):
        bad_headers = {'Authorization': 'OAuth invalid_token'}
        params = {'path': self.folder_name}
        response = requests.put(CREATE_FOLDER_URL, headers=bad_headers, params=params)
        self.assertEqual(response.status_code, 401)

    def test_create_folder_with_empty_path(self):
        params = {'path': ''}
        response = requests.put(CREATE_FOLDER_URL, headers=self.headers, params=params)
        self.assertEqual(response.status_code, 400)


if __name__ == '__main__':
    unittest.main()