import io
import json
import unittest
from unittest.mock import patch
from cep_lookup import lookup, normalize_cep


class TestCepLookup(unittest.TestCase):
    def test_normalize(self):
        self.assertEqual(normalize_cep('01001-000'), '01001000')

    def test_invalid(self):
        with self.assertRaises(ValueError):
            normalize_cep('abc')

    @patch('cep_lookup.urlopen')
    def test_lookup(self, request):
        expected = {'cep': '01001-000', 'logradouro': 'Example Street',
                    'bairro': 'Example', 'localidade': 'São Paulo', 'uf': 'SP'}
        request.return_value = io.BytesIO(json.dumps(expected).encode())
        self.assertEqual(lookup('01001-000'), expected)
        request.assert_called_once_with('https://viacep.com.br/ws/01001000/json/', timeout=10)

    @patch('cep_lookup.urlopen')
    def test_not_found(self, request):
        request.return_value = io.BytesIO(b'{"erro": true}')
        with self.assertRaisesRegex(ValueError, 'not found'):
            lookup('00000000')

    @patch('cep_lookup.urlopen', side_effect=TimeoutError)
    def test_timeout(self, request):
        with self.assertRaises(TimeoutError):
            lookup('01001000')
