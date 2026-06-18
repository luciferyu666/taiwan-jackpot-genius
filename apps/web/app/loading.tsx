export default function Loading() {
  return (
    <main className="shell loading-shell" aria-busy="true">
      <section className="loading-copy" aria-labelledby="loading-title">
        <p className="eyebrow">讀取型儀表板</p>
        <h1 id="loading-title">資料載入中</h1>
        <p>
          正在讀取公開遊戲、最新開獎與統計摘要；資料回應前不顯示推測或補造內容。
        </p>
      </section>
      <div className="skeleton skeleton-header" />
      <div className="skeleton-grid">
        <div className="skeleton skeleton-panel" />
        <div className="skeleton skeleton-panel" />
        <div className="skeleton skeleton-panel" />
      </div>
    </main>
  );
}
