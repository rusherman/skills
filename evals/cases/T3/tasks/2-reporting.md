# 任务 2（reporting，负责人 小吴）
消费 `batch.finished`，把失败原因存起来，`GET /batches/{id}` 返回给前端。
改 `contracts/batch_finished.schema.json`，字段叫 `failures`。
验收：用 mock 事件，单测通过。
