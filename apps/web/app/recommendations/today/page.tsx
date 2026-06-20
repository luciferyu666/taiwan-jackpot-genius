import type {
  LotteryGameCode,
  LotteryGameConfig,
} from "@taiwan-jackpot-genius/shared";
import type { Metadata } from "next";

import Link from "next/link";

import { LOTTERY_GAME_BY_CODE } from "@taiwan-jackpot-genius/shared/src/lottery-games";

import { SiteHeader } from "../../components/site-header";

export const metadata: Metadata = {
  title: "今日推薦展示",
  description:
    "Taiwan Jackpot Genius 今日推薦展示以 Demo Rules v0.1 呈現統計推薦概念；展示資料僅供資料分析與娛樂參考，不保證中獎。",
};

const demoRecommendations: readonly DemoRecommendation[] = [
  {
    code: "lotto649",
    mainNumbers: [3, 12, 18, 27, 33, 42],
    specialNumbers: [8],
    rationale: [
      "保留近期歷史高頻號與低頻號的混合參考。",
      "主號奇偶比例採 3:3，避免集中於單一型態。",
      "號碼分布跨低、中、高區間，方便展示範圍分散概念。",
    ],
  },
  {
    code: "super-lotto638",
    mainNumbers: [2, 9, 16, 24, 31, 37],
    specialNumbers: [6],
    rationale: [
      "第一區使用分段分布，涵蓋低位到高位號碼。",
      "第二區示範玩家選號池的獨立展示方式。",
      "熱 / 冷參考只描述歷史資料，不代表未來開獎方向。",
    ],
  },
  {
    code: "daily-cash",
    mainNumbers: [4, 11, 19, 28, 36],
    specialNumbers: [],
    rationale: [
      "五個主號符合今彩 539 選號數與範圍。",
      "示範奇偶、大小區間與歷史頻率的平衡規則。",
      "不使用會員紀錄、投注紀錄或未匯入資料。",
    ],
  },
] as const;

export default function TodayRecommendationDemoPage() {
  return (
    <main className="shell demo-page">
      <SiteHeader />

      <section className="hero-band demo-hero" aria-labelledby="today-demo-title">
        <div className="hero-copy">
          <p className="eyebrow">Demo sample</p>
          <h1 id="today-demo-title">
            <span>今日推薦</span>
            <span>展示資料</span>
          </h1>
          <p>
            這是 Taiwan Jackpot Genius 的 AI 輔助號碼推薦概念展示。頁面使用固定展示資料
            與 Demo Rules v0.1，說明如何把歷史頻率、熱門 / 冷門參考、奇偶平衡與區間分布
            轉成可閱讀的推薦卡片。
          </p>
        </div>
        <div className="status-panel demo-status-panel" aria-label="今日推薦展示狀態">
          <div>
            <span className="status-dot status-dot-warning" aria-hidden="true" />
            <span>展示資料</span>
          </div>
          <p>Model / strategy</p>
          <code>Demo Rules v0.1</code>
          <p>API boundary</p>
          <code>Static public demo, no member API</code>
        </div>
      </section>

      <section
        className="live-section"
        aria-labelledby="recommendation-demo-cards-title"
      >
        <div className="section-heading">
          <div>
            <p className="eyebrow">Recommendation Concept</p>
            <h2 id="recommendation-demo-cards-title">三款遊戲展示卡</h2>
          </div>
          <p>
            下列號碼是 deterministic demo sample，只用於展示產品流程與視覺呈現。
            實際產品化前，策略版本、特徵快照、回測與隨機基準比較都必須完整保存。
          </p>
        </div>

        <div className="recommendation-demo-grid" aria-label="今日推薦展示卡">
          {demoRecommendations.map((item) => (
            <RecommendationDemoCard item={item} key={item.code} />
          ))}
        </div>
      </section>

      <section className="api-boundary-panel" aria-label="今日推薦展示邊界">
        <div>
          <p className="eyebrow">Demo Data Policy</p>
          <h2>這不是即時推薦或會員結果</h2>
          <p>
            本頁不呼叫 POST /api/recommendations，不讀取會員推薦紀錄，也不連接對獎 API。
            展示資料只用於說明 MVP demo 的產品概念與資訊架構。
          </p>
          <Link className="detail-link" href="/history">
            查看歷史開獎查詢
          </Link>
          <Link className="detail-link" href="/trends">
            查看趨勢分析
          </Link>
        </div>
        <ul>
          <li>
            <span>歷史頻率</span>
            <p>用來說明資料特徵，不代表未來開獎機率改變。</p>
          </li>
          <li>
            <span>冷熱參考</span>
            <p>只描述已匯入資料中的相對出現狀態。</p>
          </li>
          <li>
            <span>平衡規則</span>
            <p>示範奇偶與區間分布的規則化呈現方式。</p>
          </li>
        </ul>
      </section>

      <section className="disclaimer-banner" aria-label="推薦展示重要提醒">
        <strong>重要提醒</strong>
        <p>
          推薦結果僅供資料分析與娛樂參考，不保證中獎。彩券開獎具有隨機性，
          歷史資料與展示規則不代表未來開獎判斷。本服務不販售彩券、不代購、
          不投注、不兌獎，也不代表台灣彩券官方。請年滿 18 歲並量力而為。
        </p>
      </section>
    </main>
  );
}

interface DemoRecommendation {
  readonly code: LotteryGameCode;
  readonly mainNumbers: readonly number[];
  readonly specialNumbers: readonly number[];
  readonly rationale: readonly string[];
}

function RecommendationDemoCard({ item }: { readonly item: DemoRecommendation }) {
  const game = LOTTERY_GAME_BY_CODE[item.code];

  return (
    <article className="game-card recommendation-demo-card">
      <div className="game-card-header">
        <div>
          <p className="eyebrow">展示資料</p>
          <h2>{game.name}</h2>
        </div>
        <span>Demo Rules v0.1</span>
      </div>

      <DemoRuleSummary game={game} />

      <div className="latest-number-block">
        <span>{game.mainPool.name}</span>
        <NumberSet numbers={item.mainNumbers} />
      </div>

      {item.specialNumbers.length > 0 && game.specialPool ? (
        <div className="latest-number-block">
          <span>{game.specialPool.name}</span>
          <NumberSet numbers={item.specialNumbers} variant="special" />
        </div>
      ) : null}

      <ul className="demo-rationale-list">
        {item.rationale.map((reason) => (
          <li key={reason}>{reason}</li>
        ))}
      </ul>

      <p className="trend-disclaimer">
        推薦結果僅供資料分析與娛樂參考，不保證中獎。
      </p>
    </article>
  );
}

function DemoRuleSummary({ game }: { readonly game: LotteryGameConfig }) {
  return (
    <dl className="stat-strip" aria-label={`${game.name}展示規則摘要`}>
      <div>
        <dt>主號範圍</dt>
        <dd>
          {game.mainPool.minValue}-{game.mainPool.maxValue} / 選{" "}
          {game.mainPool.pickCount}
        </dd>
      </div>
      <div>
        <dt>附加號碼</dt>
        <dd>{game.specialPool ? game.specialPool.name : "無"}</dd>
      </div>
      <div>
        <dt>資料狀態</dt>
        <dd>Demo sample</dd>
      </div>
    </dl>
  );
}

function NumberSet({
  numbers,
  variant = "main",
}: {
  readonly numbers: readonly number[];
  readonly variant?: "main" | "special";
}) {
  return (
    <div className="number-set compact-number-set" aria-label="號碼">
      {numbers.map((number) => (
        <span
          className={`number-ball ${variant === "special" ? "number-ball-special" : ""}`}
          key={number}
        >
          {number.toString().padStart(2, "0")}
        </span>
      ))}
    </div>
  );
}
