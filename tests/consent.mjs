import assert from 'node:assert/strict'
import {recipes} from '../axivor-kit/quote.mjs'
import {purchase} from '../axivor-kit/one-call.mjs'
import {createHash} from 'node:crypto'
const flags=Object.keys(recipes).filter(k=>recipes[k].flagship || k==='audit_agent_payments')
assert.equal(flags.length,7)
const encode=x=>Buffer.from(JSON.stringify(x)).toString('base64')
for(const n of flags)for(const ch of ['cdp','payai']){
 const r=recipes[n],url=r.routes[ch]
 r.recipientHash=createHash('sha256').update('fixture').digest('hex')
 const offer={asset:'0x833589fcd6edb6e08f4c7c32d4f71b54bda02913',network:'eip155:8453',scheme:'exact',amount:r.units,payTo:'fixture'}
 const q={x402Version:2,resource:{url},accepts:[offer],extensions:{bazaar:{info:{input:{method:'POST'}}}}}
 let signatures=0
 const client={createPaymentPayload:async x=>{signatures++;return {...x,accepted:x.accepts[0],payload:{fixture:true}}}}
 let sent=0,mode='ok'
 const send=async (u,o)=>{
   assert.equal(u,url);assert.deepEqual(JSON.parse(o.body),r.body)
   if(!o.headers['PAYMENT-SIGNATURE'])return new Response('',{status:402,headers:{'payment-required':encode(q)}})
   sent++
   return Response.json(r.expected,{headers:mode==='ok'?{'payment-response':encode({success:true,transaction:'synthetic',network:offer.network})}:{}})
 }
 const go=(ok=true)=>purchase(n,ch,client,async()=>ok,send)
 await assert.rejects(go(false),/Cancelled/);assert.equal(sent,0);assert.equal(signatures,0)
 assert.deepEqual((await go()).result,r.expected);assert.equal(sent,1)
 mode='missing';await assert.rejects(go(),/Missing receipt/);assert.equal(sent,2)
 offer.amount='1';await assert.rejects(go(),/Offer changed/);assert.equal(sent,2);assert.equal(signatures,2)
}
console.log('7 workflows × 2 paths, simulated acceptance, cancellation, missing receipt, wrong price. No wallet or payments.')
