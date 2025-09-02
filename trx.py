import requests
import json
import base58
import random

import config

def get_trc20_transactions() -> list:
    url = f'https://{config.tron_node_url}/v1/accounts/{config.my_address}/transactions/trc20?only_confirmed=true&limit=200&contract_address={config.usdt_address}&only_to=true'
    headers = {"accept": "application/json"}
    response = requests.get(url, headers=headers).json()
    txs = [i for i in response['data'] if i['type'] == 'Transfer']
    return txs


def generate_uniq_amount(amount: int) -> float:
    id = random.randint(1, 99999)
    return float(str(amount) + f'.0{id:05}')


def get_uniq_amount(amount: int, id: int) -> float:
    return float(str(amount) + f'.0{id:05}')