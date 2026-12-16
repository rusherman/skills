// 工单列表页。数据来自 GET /tickets，页面获得焦点时会重新拉取。
export function TicketList({ tickets }) {
  return tickets.map((t) => (
    <Row key={t.id}>
      <Title>{t.title}</Title>
      <Status value={t.status} />
    </Row>
  ));
}
