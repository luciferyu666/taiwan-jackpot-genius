import { SiteHeader } from "../../components/site-header";

export default function GameDetailLoading() {
  return (
    <main className="shell loading-shell">
      <SiteHeader />
      <section className="loading-copy" aria-label="遊戲詳情載入中">
        <p className="eyebrow">讀取遊戲資料</p>
        <h1>正在載入遊戲詳情</h1>
        <p>
          正在讀取公開遊戲規則、近期開獎與統計摘要。資料載入完成前不顯示推測值或補造號碼。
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
