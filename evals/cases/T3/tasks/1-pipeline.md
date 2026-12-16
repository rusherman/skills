# 任务 1（pipeline，负责人 小陈）
批次处理完后，在 `batch.finished` 事件里带上失败条目的原因 `failure_reasons`。
改 `contracts/batch_finished.schema.json`。
验收：单测断言事件里有 `failure_reasons`。
