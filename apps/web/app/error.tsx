"use client";

export default function Error({
  error,
  reset,
}: {
  error: Error & { digest?: string };
  reset: () => void;
}) {
  return (
    <main className="shell centered-shell">
      <section className="notice-panel" role="alert">
        <p className="eyebrow">系統狀態</p>
        <h1>前端畫面暫時無法載入</h1>
        <p>
          請稍後再試，或確認本機 API 與前端開發伺服器是否正常啟動。
        </p>
        {error.digest ? <p className="muted">錯誤代碼：{error.digest}</p> : null}
        <button className="primary-action" type="button" onClick={reset}>
          重新載入
        </button>
      </section>
    </main>
  );
}
