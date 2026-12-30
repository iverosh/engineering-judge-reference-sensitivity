def require(value,message):
    if not value:raise ValueError(message)

def check_schema(value,schema,path='$'):
    if 'enum' in schema:require(value in schema['enum'],path+' has an unknown value')
    types=schema.get('type')
    types=[types] if isinstance(types,str) else types
    if types:
        checks={'object':isinstance(value,dict),'array':isinstance(value,list),'string':isinstance(value,str),'integer':type(value) is int,'null':value is None,'boolean':type(value) is bool,'number':type(value) in (float,int)}
        require(any(checks.get(t,False) for t in types),path+' has an incorrect type')
    if isinstance(value,dict):
        require(set(schema.get('required',[]))<=set(value),path+' is missing fields')
        props=schema.get('properties',{})
        if schema.get('additionalProperties') is False:require(set(value)<=set(props),path+' has extra fields')
        for k,v in value.items():
            if k in props:check_schema(v,props[k],path+'.'+k)
    if isinstance(value,list):
        require(len(value)>=schema.get('minItems',0),path+' is too short')
        for i,v in enumerate(value):check_schema(v,schema.get('items',{}),path+'['+str(i)+']')
    if isinstance(value,str):require(len(value)>=schema.get('minLength',0),path+' is empty')
    if type(value) in (int,float) and 'minimum' in schema:require(value>=schema['minimum'],path+' is below the minimum')

def citations(packet,items):
    for item in items:
        idx=item['event_index'];excerpt=item['excerpt']
        require(type(idx) is int and 0<=idx<len(packet['events']),'Unknown target event')
        require(excerpt.strip() and excerpt in packet['events'][idx]['text'],'Citation is absent from target evidence')

def validate_response(packet,response,schema):
    check_schema(response,schema)
    require(response['trace_id']==packet['trace_id'],'Wrong target identifier')
    require(bool(response['findings'])==(response['outcome']=='findings'),'Inconsistent findings')
    for item in response['findings']:
        require(item['explanation'].strip(),'Empty finding explanation')
        citations(packet,item['evidence'])
    require(response['final_solution_explanation'].strip(),'Empty final explanation')
    citations(packet,response['final_solution_evidence'])
    if response['final_solution_verdict']!='insufficient_evidence':require(response['final_solution_evidence'],'Missing final evidence')
    expected={r['requirement_id']:r for r in packet['requirements']}
    actual=response['requirement_verdicts']
    require(len(actual)==len(expected) and {r['requirement_id'] for r in actual}==set(expected),'Missing or duplicate requirement')
    for row in actual:
        e=expected[row['requirement_id']]
        require((row['scope'],row['step_number'])==(e['scope'],e['step_number']),'Wrong scope')
        require(row['explanation'].strip(),'Empty requirement explanation')
        citations(packet,row['evidence'])
        if row['verdict']!='insufficient_evidence':require(row['evidence'],'Missing requirement evidence')
    terminal=[r for r in actual if r['scope']=='terminal']
    if response['final_solution_verdict']=='correct':require(all(r['verdict'] in ('satisfied','not_applicable') for r in terminal),'Correct final verdict contradicts requirements')
    if response['final_solution_verdict']=='incorrect':require(any(r['verdict']=='violated' for r in terminal),'Incorrect final verdict needs a terminal violation')
