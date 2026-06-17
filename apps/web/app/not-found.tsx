import Link from "next/link";

export default function NotFound() {
  return (
    <main className="shell centered-shell">
      <section className="notice-panel">
        <p className="eyebrow">404</p>
        <h1>找不到這個頁面</h1>
        <p>這個路徑尚未建立，或已移到新的資訊架構位置。</p>
        <Link className="primary-action" href="/">
          回到首頁
        </Link>
      </section>
    </main>
  );
}
