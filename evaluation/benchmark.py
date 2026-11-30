import json,time
from app import search_jobs
cases=[('llm rag',1),('fastapi sql',2),('pandas statistics',3),('react css',5),('excel sql',6)]
t=time.perf_counter(); ranks=[next(i for i,j in enumerate(search_jobs(q),1) if j['id']==target) for q,target in cases]
print(json.dumps({'dataset':'handwritten fictional jobs, 5 queries','top1_accuracy':sum(r==1 for r in ranks)/len(ranks),'mrr':sum(1/r for r in ranks)/len(ranks),'elapsed_ms':(time.perf_counter()-t)*1000},indent=2))
