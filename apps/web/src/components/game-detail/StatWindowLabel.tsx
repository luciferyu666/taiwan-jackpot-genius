export function StatWindowLabel({ label }: { readonly label: string }) {
  return (
    <span className="stat-window-label" aria-label={`資料視窗：${label}`}>
      {label}
    </span>
  );
}
