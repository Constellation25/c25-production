from fastapi import FastAPI
app=FastAPI(title='c25-production')
@app.get('/api/health')
def h(): return {'status':'ok','node':'c25-production'}
