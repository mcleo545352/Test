from enum import Enum
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


class Operation(str, Enum):
    add = "add"
    sub = "sub"
    mul = "mul"
    div = "div"


class CalcRequest(BaseModel):
    operation: Operation
    a: float
    b: float


app = FastAPI(title="Calculator API", version="0.1.0")


def _compute(op: Operation, a: float, b: float) -> float:
    if op == Operation.add:
        return a + b
    if op == Operation.sub:
        return a - b
    if op == Operation.mul:
        return a * b
    if op == Operation.div:
        if b == 0:
            raise ZeroDivisionError("division by zero")
        return a / b
    raise ValueError("unsupported operation")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/calculate")
def calculate(req: CalcRequest):
    try:
        result = _compute(req.operation, req.a, req.b)
    except ZeroDivisionError:
        raise HTTPException(status_code=400, detail="division by zero")
    return {
        "operation": req.operation,
        "a": req.a,
        "b": req.b,
        "result": result,
    }


@app.get("/calculate")
def calculate_query(operation: Operation, a: float, b: float):
    try:
        result = _compute(operation, a, b)
    except ZeroDivisionError:
        raise HTTPException(status_code=400, detail="division by zero")
    return {"operation": operation, "a": a, "b": b, "result": result}
