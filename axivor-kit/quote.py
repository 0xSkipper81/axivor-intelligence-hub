"""Standard library. Only an unsigned POST is sent, with the supplied public example."""
import base64, json, sys, http.client, hashlib
from pathlib import Path
from urllib.parse import urlsplit

ROOT = 'https://ax-x201-vgd7cd74bq-ew.a.run.app'
ASSET = '0x833589fcd6edb6e08f4c7c32d4f71b54bda02913'
RECIPES = json.loads(Path(__file__).with_name('recipes.json').read_text(encoding='utf-8'))

def verify(q, recipe, url):
    a, = q['accepts']
    if not (q['x402Version'] == 2 and q['resource']['url'] == url
            and a['network'] == 'eip155:8453' and a['scheme'] == 'exact'
            and a['asset'].lower() == ASSET and a['amount'] == recipe['units']
            and hashlib.sha256(a['payTo'].lower().encode()).hexdigest() == recipe['recipientHash']
            and q['extensions']['bazaar']['info']['input']['method'] == 'POST'):
        raise ValueError('Offer changed. Stop and review the live catalog.')
    return q

def quote(name, channel='cdp'):
    r = RECIPES[name]
    url = r['routes'][channel]
    if not url.startswith(ROOT + '/'):
        raise ValueError('Unexpected host')
    conn = http.client.HTTPSConnection(urlsplit(ROOT).hostname, timeout=30)
    try:
        conn.request('POST', urlsplit(url).path, json.dumps(r['body']).encode(),
                     {'Content-Type': 'application/json'})
        response = conn.getresponse()
        if response.status != 402:
            raise RuntimeError(f'Expected an unpaid 402, got {response.status}')
        return verify(json.loads(base64.b64decode(response.getheader('payment-required'), validate=True)), r, url)
    finally:
        conn.close()

if __name__ == '__main__':
    args = sys.argv[1:] or ['reconcile_datasets']
    if args[0] not in RECIPES or len(args)>2 or (len(args)==2 and args[1] not in ('cdp','payai')):
        sys.exit('Usage: python3 quote.py OPERATION [cdp|payai]')
    try:
        offer = quote(*args)
    except RuntimeError as error:
        sys.exit(f'{error}. Check the operation, route and request schema. No payment sent.')
    except (OSError, http.client.HTTPException):
        sys.exit('Quote connection failed. Check connectivity. No payment sent.')
    except (ValueError, KeyError, TypeError, IndexError, AttributeError):
        sys.exit('Incomplete or changed offer. Stop and compare the live catalog. No payment sent.')
    print('402 verified · Base USDC', RECIPES[args[0]]['usdc'], offer['resource']['url'], '· no payment sent')
