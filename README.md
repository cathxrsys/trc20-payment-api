# trc20-payment-api
TRC20 TRX Tron payment gateway API

TRX payment gateway API, using trongrid public free api.<br>
using numbers after dot for diff payments<br><br>

Setup:

```bash
python3 -m venv myenv
source myenv/bin/activate

python3 -m pip install -r requirements.txt
```

Run API:

```bash
python3 main.py
```

Run check script:

```bash
python3 check.py
```

Use gunicorn and docker for production.