// 发货单列表
export const load = () => fetch("/shipments").then((r) => r.json());
export const Row = ({ s }) => <tr><td>{s.id}</td><td>{s.customer_name}</td></tr>;
