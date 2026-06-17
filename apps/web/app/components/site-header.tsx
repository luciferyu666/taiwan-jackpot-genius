import Link from "next/link";

import { appName } from "@/src/lib/env";

export function SiteHeader() {
  return (
    <header className="topbar" aria-label="主導覽">
      <Link className="brand" href="/" aria-label="Taiwan Jackpot Genius 首頁">
        <span className="brand-mark" aria-hidden="true">
          TJG
        </span>
        <span>
          <span className="brand-title">{appName}</span>
          <span className="brand-subtitle">資料分析工作台</span>
        </span>
      </Link>
      <nav className="nav-links" aria-label="主要功能">
        <Link href="/history">歷史</Link>
        <Link href="/analytics">分析</Link>
        <Link href="/recommend">推薦</Link>
        <Link href="/dashboard/recommendations">會員</Link>
        <Link href="/admin">管理</Link>
      </nav>
    </header>
  );
}
