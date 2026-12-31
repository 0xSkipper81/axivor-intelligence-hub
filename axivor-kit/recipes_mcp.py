"""Local stdio MCP. No network, file writes, signing or arbitrary URL parameters."""
import json,sys
from pathlib import Path
RECIPES = json.loads(Path(__file__).with_name("recipes.json").read_text(encoding="utf-8"))

versions=['2025-11-25','2025-06-18','2025-03-26','2024-11-05']
def handle(msg):
    method=msg.get('method')
    if 'id' not in msg:return
    params=msg.get('params',{})
    out={'jsonrpc':'2.0','id':msg['id']}
    if method=='initialize':
        v=params.get('protocolVersion')
        result={'protocolVersion':v if v in versions else versions[0],
                'capabilities':{'tools':{}},'serverInfo':{'name':'axivor-recipes','version':'1.0.0'}}
    elif method=='ping':result={}
    elif method=='tools/list':
        result={'tools':[{'name':'axivor_recipe','description':'Get a labeled synthetic request, expected result and price. Offline only. Never executes analytics or payments.',
            'inputSchema':{'type':'object','properties':{'operation':{'type':'string','enum':sorted(RECIPES)}},
                           'required':['operation'],'additionalProperties':False},
            'annotations':{'readOnlyHint':True,'destructiveHint':False,
                           'idempotentHint':True,'openWorldHint':False}}]}
    elif method=='tools/call' and params.get('name')=='axivor_recipe':
        args=params.get('arguments',{})
        good=isinstance(args,dict) and set(args)=={'operation'} and isinstance(args['operation'],str) and args['operation'] in RECIPES
        result={'isError':not good,'content':[{'type':'text','text':
                ('Synthetic example only. No live call.\n'+json.dumps(RECIPES[args['operation']])) if good else 'Select a listed operation.'}]}
    else:return dict(out,error={'code':-32601,'message':'Method not found'})
    return dict(out,result=result)

if __name__=='__main__':
    for line in sys.stdin:
        try:reply=handle(json.loads(line))
        except (ValueError,TypeError,AttributeError,RecursionError):
            reply={'jsonrpc':'2.0','id':None,'error':{'code':-32600,'message':'Invalid request'}}
        if reply is not None:print(json.dumps(reply),flush=True)
