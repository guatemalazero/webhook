from worker_app.broker import broker

@broker.task
async def create_bot_notificator(task_id: str):
    pass