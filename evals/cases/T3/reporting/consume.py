"""收到事件先按本镜像内的 schema 校验，不合格的进死信队列，不会自动重放。"""
from jsonschema import validate, ValidationError
from reporting.contracts import load_schema

def on_batch_finished(event, store, dead_letter):
    try:
        validate(event, load_schema("batch_finished"))
    except ValidationError:
        dead_letter.put(event)
        return
    store.save_batch(event["batch_id"], event["total"], event["failed"])
