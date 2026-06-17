import type { Metadata } from "next";

import { SiteHeader } from "../../components/site-header";
import { MemberRecommendationsClient } from "./member-recommendations-client";

export const metadata: Metadata = {
  title: "會員推薦紀錄 | Taiwan Jackpot Genius",
  description:
    "登入後產生並保存 Taiwan Jackpot Genius 的負責任推薦紀錄。",
};

export default function MemberRecommendationsPage() {
  return (
    <main className="shell member-page">
      <SiteHeader />
      <MemberRecommendationsClient />
    </main>
  );
}
