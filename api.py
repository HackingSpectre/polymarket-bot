from fastapi import FastAPI
from logger import Logger

app = FastAPI()
logger = Logger()

@app.get("/logs")
def get_logs(limit: int = 100):
    """Get recent logs."""
    return logger.get_logs(limit)

@app.get("/performance")
def get_performance():
    """Aggregate performance metrics."""
    logs = logger.get_logs(1000)
    # Simple aggregation
    total_actions = len(logs)
    return {"total_actions": total_actions, "logs": logs[:10]}