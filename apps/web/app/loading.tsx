export default function Loading() {
  return (
    <main className="shell loading-shell" aria-busy="true">
      <div className="skeleton skeleton-header" />
      <div className="skeleton-grid">
        <div className="skeleton skeleton-panel" />
        <div className="skeleton skeleton-panel" />
        <div className="skeleton skeleton-panel" />
      </div>
    </main>
  );
}
