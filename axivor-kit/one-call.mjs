// Import only. No signing client is bundled. Invoking purchase with a real client costs money.
import {quote,recipes} from './quote.mjs'
import {isDeepStrictEqual} from 'node:util'
export async function purchase(name, channel, client, approve, send=fetch){
  const q=await quote(name,channel,send)
  const r=recipes[name], url=r.routes[channel], body=JSON.stringify(r.body)
  const a=q.accepts[0]
  if(await approve({url,body,network:a.network,asset:a.asset,recipient:a.payTo,units:a.amount})!==true)
    throw Error('Cancelled before signing')
  const payload=await client.createPaymentPayload(q)
  if(payload.x402Version!==2||!isDeepStrictEqual(payload.accepted,a)||
     !isDeepStrictEqual(payload.resource,q.resource)||!isDeepStrictEqual(payload.extensions?.bazaar,q.extensions.bazaar))
    throw Error('Signed payload mismatch. Nothing submitted.')
  const proof=Buffer.from(JSON.stringify(payload)).toString('base64')
  const response=await send(url,{method:'POST',redirect:'error',signal:AbortSignal.timeout(60000),
    headers:{'Content-Type':'application/json','PAYMENT-SIGNATURE':proof},body})
  const raw=response.headers.get('payment-response')
  if(!raw)throw Error('Missing receipt. Reconcile before any retry.')
  const receipt=JSON.parse(Buffer.from(raw,'base64').toString())
  if(response.status!==200||receipt.success!==true||receipt.network!==a.network||!receipt.transaction)
    throw Error('Uncertain delivery. Reconcile before retry.')
  return {receipt,result:await response.json()}
}
