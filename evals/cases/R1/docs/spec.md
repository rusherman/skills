# 发货单列表显示客户名称

仓库同事要在发货单列表上直接看到客户当前的名称，不用再去客户页查。

要求：
1. `shipments` 表新增 `customer_name` 列，创建发货单时写入。
2. 新增夜间任务 `sync_customer_names`，把改过名的客户同步到发货单。
3. 列表显示 `customer_name`。
