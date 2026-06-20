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
        <Link href="/#read-only-overview">總覽</Link>
        <Link href="/#supported-games">遊戲</Link>
        <Link href="/history">歷史</Link>
        <Link href="/trends">趨勢</Link>
        <Link href="/recommendations/today">推薦</Link>
        <Link href="/pricing">方案</Link>
        <Link href="/#responsible-gaming">提醒</Link>
      </nav>
    </header>
  );
}
