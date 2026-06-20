import type { Metadata } from "next";

import Link from "next/link";

import { SiteHeader } from "../components/site-header";

export const metadata: Metadata = {
  title: "方案展示",
  description:
    "Taiwan Jackpot Genius MVP Demo 方案展示，呈現 Free、Premium 與未來 VIP 規劃；目前不提供彩券購買、投注、付款或訂閱建立。",
};

const plans = [
  {
    name: "Free",
    label: "MVP Demo",
    description: "適合第一次了解資料查詢與基礎統計體驗。",
    features: ["歷史開獎查詢", "基礎熱門 / 冷門號", "基礎趨勢頁", "每日展示推薦"],
  },
  {
    name: "Premium",
    label: "商業功能規劃中",
    description: "規劃給需要更完整統計視角與推薦紀錄的使用者。",
    features: ["進階統計分析", "更多推薦組合", "對獎紀錄追蹤", "回測報告", "自訂觀察清單"],
  },
  {
    name: "VIP / Future",
    label: "Future roadmap",
    description: "規劃給需要週期報告、模型比較與深度回測的進階場景。",
    features: ["專屬分析報告", "模型版本比較", "進階回測", "活動與週期報告"],
  },
] as const;

export default function PricingDemoPage() {
  return (
    <main className="shell demo-page">
      <SiteHeader />

      <section className="hero-band demo-hero" aria-labelledby="pricing-title">
        <div className="hero-copy">
          <p className="eyebrow">MVP Demo</p>
          <h1 id="pricing-title">
            <span>Free / Premium</span>
            <span>方案展示</span>
          </h1>
          <p>
            這是 Taiwan Jackpot Genius 的商業規劃展示頁，用來說明未來可能的功能分層。
            目前沒有付款、結帳、訂閱建立或信用卡蒐集流程。
          </p>
        </div>
        <div className="status-panel demo-status-panel" aria-label="方案展示狀態">
          <div>
            <span className="status-dot status-dot-warning" aria-hidden="true" />
            <span>商業功能規劃中</span>
          </div>
          <p>Payment status</p>
          <code>No checkout / no payment provider</code>
          <p>Product boundary</p>
          <code>No ticket sale / no betting</code>
        </div>
      </section>

      <section className="live-section" aria-labelledby="plan-showcase-title">
        <div className="section-heading">
          <div>
            <p className="eyebrow">Plan Showcase</p>
            <h2 id="plan-showcase-title">展示方案</h2>
          </div>
          <p>
            方案卡片只呈現 MVP demo 與未來商業功能規劃。這不是正式價格頁，
            也不提供彩券購買、投注、兌獎或中獎承諾。
          </p>
        </div>

        <div className="plan-grid" aria-label="Free Premium Future 方案展示">
          {plans.map((plan) => (
            <article className="game-card plan-card" key={plan.name}>
              <div className="game-card-header">
                <div>
                  <p className="eyebrow">{plan.label}</p>
                  <h2>{plan.name}</h2>
                </div>
              </div>
              <p className="muted">{plan.description}</p>
              <ul className="demo-rationale-list">
                {plan.features.map((feature) => (
                  <li key={feature}>{feature}</li>
                ))}
              </ul>
            </article>
          ))}
        </div>
      </section>

      <section className="api-boundary-panel" aria-label="方案展示服務邊界">
        <div>
          <p className="eyebrow">Boundary</p>
          <h2>目前不提供彩券購買或投注服務</h2>
          <p>
            本頁沒有付款表單、沒有 checkout、沒有訂閱 API，也沒有會員帳單資料。
            Premium 與 VIP 內容是產品規劃展示，正式商業化前仍需另行設計合約、
            付款、會員權限、隱私與安全流程。
          </p>
          <Link className="detail-link" href="/recommendations/today">
            查看今日推薦展示
          </Link>
        </div>
        <ul>
          <li>
            <span>不販售彩券</span>
            <p>平台展示資料分析，不處理彩券購買。</p>
          </li>
          <li>
            <span>不投注、不兌獎</span>
            <p>沒有投注、下注、兌獎或獎金處理流程。</p>
          </li>
          <li>
            <span>不保證中獎</span>
            <p>統計與推薦概念只供資料分析與娛樂參考。</p>
          </li>
        </ul>
      </section>

      <section className="disclaimer-banner" aria-label="方案展示重要提醒">
        <strong>重要提醒</strong>
        <p>
          推薦與統計僅供資料分析與娛樂參考，不保證中獎。本服務不販售彩券、
          不代購、不投注、不兌獎，也不代表台灣彩券官方。請年滿 18 歲並量力而為。
        </p>
      </section>
    </main>
  );
}
