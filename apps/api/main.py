from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Stock Agent API")

class ReportRequest(BaseModel):
    symbol: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/report/build")
def build_report(req: ReportRequest):
    return {
        "symbol": req.symbol,
        "summary": f"{req.symbol} 当前处于示例分析阶段",
        "trend": "震荡偏强",
        "risk": "中等",
        "conclusion": "该报告为本地示例数据，用于验证 Agent 输出结构"
    }

