import {readFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
import {pathToFileURL} from 'node:url'
export const recipes=JSON.parse(readFileSync(new URL('./recipes.json',import.meta.url)))
export async function quote(name,channel='cdp',send=fetch){
  const r=recipes[name]
  if(!Object.hasOwn(recipes,name)||!['cdp','payai'].includes(channel))throw Error('Choose a listed operation and cdp or payai')
  const url=r.routes[channel]
  if(new URL(url).origin!=='https://ax-x201-vgd7cd74bq-ew.a.run.app')throw Error('Unexpected origin')
  const response=await send(url,{method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify(r.body),redirect:'error',signal:AbortSignal.timeout(30000)})
  if(response.status!==402)throw Error('Expected unpaid 402, got '+response.status)
  const q=JSON.parse(Buffer.from(response.headers.get('payment-required'),'base64').toString('utf8'))
  await response.body?.cancel()
  const a=q.accepts[0]
  if(q.x402Version!==2||q.resource.url!==url||q.accepts.length!==1||
    a.network!=='eip155:8453'||a.scheme!=='exact'||a.amount!==r.units||
    a.asset.toLowerCase()!=='0x833589fcd6edb6e08f4c7c32d4f71b54bda02913'||
    createHash('sha256').update(a.payTo.toLowerCase()).digest('hex')!==r.recipientHash||
    q.extensions.bazaar.info.input.method!=='POST')throw Error('Offer changed. Stop and review.')
  return q
}
if(process.argv[1]&&pathToFileURL(process.argv[1]).href===import.meta.url){
  const [name='reconcile_datasets',channel='cdp']=process.argv.slice(2)
  const q=await quote(name,channel)
  console.log('402 verified · Base USDC',recipes[name].usdc,q.resource.url,'· no payment sent')
}
