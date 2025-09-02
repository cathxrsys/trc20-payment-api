from flask import Flask, request
from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime

import config
import trx
import db


app = Flask(__name__)


@app.route('/api/v1/create_payment/')
def create_payment():
    uid = request.args.get('uid')
    amount = request.args.get('amount')
    token = request.args.get('token')
    if token == config.token:
        payment = db.create_payment(amount, uid)
        return {'result': 'success',
                'payment_id': payment['id'],
                'payment_token': payment['token'],
                'address': config.my_address,
                'amount': trx.get_uniq_amount(int(amount), int(payment['id']))}
    else:
        return {'result': 'unauthorized'}


@app.route('/api/v1/remove_payment/')
def remove_payment():
    id = request.args.get('id')
    uid = request.args.get('uid')
    token = request.args.get('token')
    if token == config.token:
        payment = db.get_payment(id)
        if int(payment[1]) == int(uid):
            db.remove_payment(id)
            return {'result': 'success'}
        else:
            return {'result': 'error', 'error': 'unauthorized uid'}
    else:
        return {'result': 'unauthorized'}


@app.route('/api/v1/check_payment/')
def check_payment():
    id = request.args.get('id')
    uid = request.args.get('uid')
    token = request.args.get('token')
    if token == config.token:
        payment = db.get_payment(id)
        if int(payment[1]) == int(uid):
            result = db.check_payment(id)
            if result is None:
                return {'result': 'error', 'error': 'Payment not found'}
            else:
                return {'result': 'success', 'status': result['status']}
        else:
            return {'result': 'error', 'error': 'unauthorized uid'}
    else:
        return {'result': 'unauthorized'}


@app.route('/api/v1/get_payment/')
def get_payment():
    id = request.args.get('id')
    uid = request.args.get('uid')
    token = request.args.get('token')
    if token == config.token:
        payment = db.get_payment(id)
        if payment and int(payment[1]) == int(uid):
            return {
                'result': 'success',
                'amount': payment[3],
                'address': config.my_address
            }
        else:
            return {'result': 'error', 'error': 'unauthorized or not found'}
    else:
        return {'result': 'unauthorized'}


def check_payments():
    ids = [i['value'] for i in trx.get_trc20_transactions()]
    print(datetime.now(), ': Transactions:', ids)
    for payment in db.get_non_accepted_payments():
        uniq_amount = trx.get_uniq_amount(int(payment[3]), payment[0])
        if str(uniq_amount).replace('.', '') in ids:
            db.accept_payment(payment[0])
            print(f'Payment #{payment[0]} successfully accepted')


scheduler = BackgroundScheduler()
scheduler.add_job(check_payments, 'interval', seconds=30)
scheduler.start()