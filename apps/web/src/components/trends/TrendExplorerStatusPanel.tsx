import type { DashboardState } from "@/src/lib/dashboard-data";
import type { TrendExplorerStatusViewModel } from "@/src/lib/trend-explorer-data";

export function TrendExplorerStatusPanel({
  state,
}: {
  readonly state: TrendExplorerStatusViewModel;
}) {
  return (
    <div className={`dashboard-state-panel state-${state.status}`}>
      <div>
        <StatePill status={state.status} />
        <strong>{state.label}</strong>
      </div>
      <p>{state.message}</p>
      {state.detail ? <p>{state.detail}</p> : null}
    </div>
  );
}

function StatePill({ status }: { readonly status: DashboardState }) {
  const labelByStatus: Record<DashboardState, string> = {
    empty: "EMPTY",
    error: "ERROR",
    fallback: "FALLBACK",
    partial: "PARTIAL",
    ready: "READY",
  };

  return <span className={`state-pill state-${status}`}>{labelByStatus[status]}</span>;
}
