from app import search_jobs, skill_gap, Memory, dispatch, run_agent
from types import SimpleNamespace as S
def test_search(): assert search_jobs('llm rag')[0]['id']==1
def test_gap(): assert skill_gap('python',1)['missing']==['llm','pytorch','rag']
def test_memory(tmp_path):
    m=Memory(tmp_path/'test.db');m.add('a','user','hello');assert m.get('a')[0]['content']=='hello';assert m.get('b')==[]
def test_agent():
    call=S(id='1',function=S(name='search_jobs',arguments='{"query":"rag"}'))
    class Message:
        tool_calls=[call]
        def model_dump(self,**kwargs): return {'role':'assistant','tool_calls':[]}
    responses=iter([Message(),S(tool_calls=[],content='done')])
    client=S(chat=S(completions=S(create=lambda **kw:S(choices=[S(message=next(responses))]))))
    assert run_agent(client,[],'mock')['tools']==['search_jobs']
