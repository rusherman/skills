"""各服务独立部署，构建时把 contracts/ 打进镜像。"""
def publish_finished(bus, batch):
    bus.emit("batch.finished", {"batch_id": batch.id, "total": len(batch.items),
                                "failed": sum(i.failed for i in batch.items)})
