import traceback
import uvicorn
from fastapi import FastAPI, HTTPException
from pre_processing import PreProcessor, UserInput
from log_call import LogCall
from log_new_task import LogTask
from log_email import LogEmail, EmailInput
from next_action import NextAction


app = FastAPI(
    title="FollowThru API",
    version="1.0.0",
    description="FollowThru API",
)

@app.post("/processes")
def process(user_input: UserInput):
    processor = PreProcessor(user_input)
    result = processor.pre_processing_output()
    return result

@app.post("/log_call")
def log_call(user_input: UserInput):
    logging_call = LogCall(user_input)
    result = logging_call.log_call_output()
    return result

@app.post("/log_task")
def task_call(user_input: UserInput):
    logging_task = LogTask(user_input)
    result = logging_task.log_task_output()
    return result

@app.post("/log_email")
def log_email(payload: EmailInput):
    return LogEmail(payload).log_email_output()

@app.post("/next_action")
def next_action(user_input: UserInput):
    next_action_creation = NextAction(user_input)
    result = next_action_creation.next_action_output()
    return result




# @app.post("/log_call")
# def log_call(user_input: UserInput):
#     try:
#         logging_call = LogCall(user_input)
#         return logging_call.log_call_output()
#     except Exception as e:
#         traceback.print_exc()  # prints full stack trace in your terminal
#         raise HTTPException(status_code=500, detail=str(e))







if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)