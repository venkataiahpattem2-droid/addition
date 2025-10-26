import logging
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import uvicorn

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Addition API")

class AdditionRequest(BaseModel):
    numbers: List[float]

class AdditionResponse(BaseModel):
    result: float
    operation: str = "addition"
    numbers_count: int

@app.post("/add", response_model=AdditionResponse)
async def add_numbers(request: AdditionRequest):
    logger.info(f"Received addition request with {len(request.numbers)} numbers")
    
    if not request.numbers:
        logger.warning("Empty numbers list received")
        raise HTTPException(status_code=400, detail="Numbers list cannot be empty")
    
    try:
        result = sum(request.numbers)
        logger.info(f"Addition completed successfully. Result: {result}")
        
        return AdditionResponse(
            result=result,
            numbers_count=len(request.numbers)
        )
    except Exception as e:
        logger.error(f"Error in addition: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
