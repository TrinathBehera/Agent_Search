from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import HTTPException, status
from .agent import agent_calling

app = FastAPI()


class Item(BaseModel):
    prompt:str

@app.get("/hello")
def hello():
    return {"message": "Hello from FastAPI"}

@app.post("/prompts")
def create_item(prompts: Item):
    try:
        print(prompts)

        if not prompts.prompt:
            raise HTTPException(
                status_code=400,
                detail="Prompt cannot be empty"
            )

        response = agent_calling(prompts.prompt)

        return {
            "status": "success",
            "response": response
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Internal Server Error: {str(e)}"
        )