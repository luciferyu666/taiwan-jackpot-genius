import Link from "next/link";
import type { LotteryGameCode } from "@taiwan-jackpot-genius/shared";

import { apiBaseUrl, appName } from "@/src/lib/env";

interface GameSummary {
  readonly code: LotteryGameCode;
  readonly name: string;
  readonly range: string;
  readonly drawCadence: string;
  readonly primaryRoute: string;
  readonly accent: "green" | "blue" | "amber";
  readonly sampleNumbers: readonly number[];
  readonly specialNumber?: number;
}

const games: readonly GameSummary[] = [
  {
    code: "lotto649",
    name: "大樂透",
    range: "主區 1-49，選 6 號",
    drawCadence: "每週二、五",
    primaryRoute: "/games/lotto649",
    accent: "green",
    sampleNumbers: [6, 12, 19, 27, 35, 46],
    specialNumber: 8,
  },
  {
    code: "super-lotto638",
    name: "威力彩",
    range: "第一區 1-38，第二區 1-8",
    drawCadence: "每週一、四",
    primaryRoute: "/games/super-lotto638",
    accent: "blue",
    sampleNumbers: [3, 11, 18, 24, 32, 37],
    specialNumber: 5,
  },
  {
    code: "daily-cash",
    name: "今彩539",
    range: "主區 1-39，選 5 號",
    drawCadence: "週一至週六",
    primaryRoute: "/games/daily-cash",
    accent: "amber",
    sampleNumbers: [2, 9, 16, 25, 33],
  },
];

const workflowItems = [
  {
    label: "歷史開獎",
    href: "/history",
    detail: "查詢已匯入的 draw fixture 與後續正式資料。",
  },
  {
    label: "趨勢分析",
    href: "/analytics",
    detail: "檢視熱門號、冷門號、頻率與遺漏期數。",
  },
  {
    label: "產生推薦",
    href: "/recommend",
    detail: "以規則與統計特徵產生一次性推薦。",
  },
];

export default function Home() {
  return (
    <main className="shell">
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
          <Link href="/admin">管理</Link>
        </nav>
      </header>

      <section className="hero-band" aria-labelledby="home-title">
        <div className="hero-copy">
          <p className="eyebrow">WBS-06.01 Frontend Scaffold</p>
          <h1 id="home-title">
            <span>彩券資料、統計</span>
            <span>與推薦的</span>
            <span>單一工作台</span>
          </h1>
          <p>
            目前前端先建立可執行骨架，銜接現有 FastAPI 遊戲規則、歷史開獎、
            統計與推薦 API。後續頁面會依照使用者流程逐步補齊。
          </p>
        </div>
        <div className="status-panel" aria-label="本機開發狀態">
          <div>
            <span className="status-dot" aria-hidden="true" />
            <span>Frontend ready</span>
          </div>
          <p>API Base URL</p>
          <code>{apiBaseUrl}</code>
        </div>
      </section>

      <section className="game-grid" aria-label="支援遊戲">
        {games.map((game) => (
          <article className={`game-card accent-${game.accent}`} key={game.code}>
            <div className="game-card-header">
              <div>
                <p className="eyebrow">{game.code}</p>
                <h2>{game.name}</h2>
              </div>
              <span>{game.drawCadence}</span>
            </div>
            <p className="muted">{game.range}</p>
            <NumberSet
              numbers={game.sampleNumbers}
              {...(game.specialNumber === undefined
                ? {}
                : { specialNumber: game.specialNumber })}
            />
            <div className="card-actions">
              <Link href={game.primaryRoute}>查看遊戲</Link>
              <Link href={`/recommend?game=${game.code}`}>產生推薦</Link>
            </div>
          </article>
        ))}
      </section>

      <section className="workflow-band" aria-label="核心流程">
        <div>
          <p className="eyebrow">MVP workflow</p>
          <h2>從資料查詢到負責任推薦</h2>
        </div>
        <div className="workflow-list">
          {workflowItems.map((item) => (
            <Link className="workflow-item" href={item.href} key={item.href}>
              <span>{item.label}</span>
              <p>{item.detail}</p>
            </Link>
          ))}
        </div>
      </section>

      <section className="disclaimer-banner" aria-label="重要提醒">
        <strong>重要提醒</strong>
        <p>
          推薦內容僅依歷史資料、統計特徵與模型規則產生；彩券開獎具有隨機性，
          不保證中獎、不構成投資報酬承諾。本服務不販售彩券、不代購彩券，
          也不代表台灣彩券官方。請年滿 18 歲並量力而為。
        </p>
      </section>
    </main>
  );
}

function NumberSet({
  numbers,
  specialNumber,
}: {
  readonly numbers: readonly number[];
  readonly specialNumber?: number;
}) {
  return (
    <div className="number-set" aria-label="號碼示意">
      {numbers.map((number) => (
        <span className="number-ball" key={number}>
          {number.toString().padStart(2, "0")}
        </span>
      ))}
      {specialNumber !== undefined ? (
        <span className="number-ball number-ball-special">
          {specialNumber.toString().padStart(2, "0")}
        </span>
      ) : null}
    </div>
  );
}
