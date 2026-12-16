批次重算：POST /recalc 受理后由 worker 逐条计算，结果再由 sync 写入结算台账。客户看到的账单读的是结算台账。
`batch.state=processed` 表示 worker 已处理完全部条目，不论单条成败。同步任务每 15 分钟一次。
