import asyncio
import os
from datetime import datetime
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import json
from decimal import Decimal
import math


import trx
import db
import config


def check_payments():
    ids = [i['value'] for i in trx.get_trc20_transactions()]
    print(datetime.now(), ': Transactions:', ids)
    for payment in db.get_non_accepted_payments():
        uniq_amount = trx.get_uniq_amount(int(payment[3]), payment[0])
        if str(uniq_amount).replace('.', '') in ids:
            db.accept_payment(payment[0])
            print(f'Payment #{payment[0]} successfull accepted')



if __name__ == '__main__':
    scheduler = AsyncIOScheduler()
    scheduler.add_job(check_payments, 'interval', seconds=config.CHECK_INTERVAL)
    scheduler.start()
    print('Checking...')

    try:
        asyncio.get_event_loop().run_forever()
    except (KeyboardInterrupt, SystemExit):
        pass