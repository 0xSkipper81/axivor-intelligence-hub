"""One unsigned POST. Standard library only, no redirect, no signing."""
import base64
import http.client
import json
from pathlib import Path

host = 'nvm---ax-x201-vgd7cd74bq-ew.a.run.app'
path = '/v1/research-intelligence/verify_claim'
op = json.loads(Path(__file__).with_name('verify_claim.json').read_text())
payload = op['requestBody']['content']['application/json']['example']
print('Expected offline summary:', op['responses']['200']['content']['application/json']['example']['summary'])
client = http.client.HTTPSConnection(host, timeout=60)
try:
    client.request('POST', path, json.dumps(payload).encode(), {'Content-Type': 'application/json'})
    r = client.getresponse()
    if r.status != 402 or r.getheader('payment-response'):
        raise SystemExit(f'Unexpected HTTP {r.status}. Stop.')
    q = json.loads(base64.b64decode(r.getheader('payment-required'), validate=True))
    a, = q['accepts']
    expected = ('exact','eip155:8453','50000','0x833589fcd6edb6e08f4c7c32d4f71b54bda02913','0xc80d786cdbc5286854bd666b4cdb1ad985ca2c39')
    if (q['x402Version'] != 2 or q['resource']['url'] != 'https://' + host + path
        or q['extensions']['bazaar']['info']['input']['method'] != 'POST'
        or (a['scheme'],a['network'],a['amount'],a['asset'].lower(),a['payTo'].lower()) != expected
        or a['extra'] != {'name':'USD Coin','version':'2'}):
        raise SystemExit('Offer differs from documented terms. Stop.')
    print('Unsigned HTTP 402, Base Mainnet 0.050 USDC. No purchase.')
finally:
    client.close()
