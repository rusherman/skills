// 数据来自 reporting 的 GET /batches/{id}
export const BatchDetail = ({ batch }) => <Summary total={batch.total} failed={batch.failed} />;
