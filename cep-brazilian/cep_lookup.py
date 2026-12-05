import argparse
import json
import re
from urllib.request import urlopen


def normalize_cep(cep):
    if not re.fullmatch(r'[0-9]{5}-?[0-9]{3}', cep):
        raise ValueError('CEP must contain eight digits')
    return cep.replace('-', '')


def lookup(cep):
    cep = normalize_cep(cep)
    with urlopen(f'https://viacep.com.br/ws/{cep}/json/', timeout=10) as response:
        data = json.load(response)
    if str(data.get('erro', False)).lower() == 'true':
        raise ValueError('CEP not found')
    return {key: data[key] for key in ('cep', 'logradouro', 'bairro', 'localidade', 'uf')}


def main():
    parser = argparse.ArgumentParser(description='Look up a Brazilian postal code')
    parser.add_argument('cep')
    args = parser.parse_args()
    try:
        print(json.dumps(lookup(args.cep), ensure_ascii=False, indent=2))
    except (ValueError, OSError, KeyError) as exc:
        parser.exit(1, f'Error: {exc}\n')


if __name__ == '__main__':
    main()
