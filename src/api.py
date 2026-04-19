from fastapi import FastAPI
app = FastAPI()

@app.post('/analyze')

async def analyze(text: str):
    print(text)
    return {'hello': 'world'}