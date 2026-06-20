import { expect, test, type Page } from "@playwright/test";

const gameRoutes = [
  { code: "lotto649", name: "大樂透", path: "/games/lotto649" },
  { code: "super-lotto638", name: "威力彩", path: "/games/super-lotto638" },
  { code: "daily-cash", name: "今彩 539", path: "/games/daily-cash" },
] as const;

const publicRouteMetadata = [
  {
    description: /台灣彩券歷史資料分析.*不保證中獎/,
    path: "/",
    title: /台灣彩券歷史資料分析.*Taiwan Jackpot Genius/,
  },
  ...gameRoutes.map((game) => ({
    description: new RegExp(`${game.name}.*歷史開獎資料.*不保證中獎`),
    path: game.path,
    title: new RegExp(`${game.name}歷史資料.*Taiwan Jackpot Genius`),
  })),
  {
    description: /歷史開獎資料.*理性投注提醒.*不保證中獎/,
    path: "/history",
    title: /歷史開獎資料.*Taiwan Jackpot Genius/,
  },
  {
    description: /統計趨勢.*歷史資料.*不保證中獎/,
    path: "/trends",
    title: /統計趨勢.*Taiwan Jackpot Genius/,
  },
  {
    description: /今日推薦展示.*Demo Rules v0\.1.*不保證中獎/,
    path: "/recommendations/today",
    title: /今日推薦展示.*Taiwan Jackpot Genius/,
  },
  {
    description: /方案展示.*Free.*Premium.*不提供彩券購買/,
    path: "/pricing",
    title: /方案展示.*Taiwan Jackpot Genius/,
  },
] as const;

const responsiveRoutes = [
  { needsComplianceCopy: true, path: "/" },
  { needsComplianceCopy: true, path: "/history" },
  {
    needsComplianceCopy: true,
    path: "/history?game=not-a-game&limit=999&view=grid&q=abc",
  },
  { needsComplianceCopy: true, path: "/trends" },
  {
    needsComplianceCopy: true,
    path: "/trends?game=not-a-game&limit=999&top=999&view=grid",
  },
  { needsComplianceCopy: true, path: "/recommendations/today" },
  { needsComplianceCopy: true, path: "/pricing" },
  ...gameRoutes.map((game) => ({ needsComplianceCopy: true, path: game.path })),
  { needsComplianceCopy: false, path: "/games/not-a-game" },
] as const;

const forbiddenWordingPattern = /必中|保證|精準預測|破解|穩賺|補償效應/;
const stackTracePattern =
  /Unhandled Runtime Error|Stack trace|Traceback|webpack-internal|node_modules|TypeError:/i;

test("homepage renders the read-only dashboard route safely", async ({ page }) => {
  await page.goto("/");

  await expect(
    page.getByRole("heading", {
      level: 1,
      name: /台灣彩券\s*歷史資料分析\s*與統計推薦平台/,
    }),
  ).toBeVisible();
  await expect(page.locator("main").last()).toBeVisible();
  await expect(page.getByText("Taiwan Jackpot Genius").first()).toBeVisible();
  await expect(page.getByText("Web App MVP Demo").first()).toBeVisible();
  await expect(page.getByText("AI 輔助號碼推薦概念").first()).toBeVisible();
  await expect(page.getByText("不販售彩券").last()).toBeVisible();

  for (const game of gameRoutes) {
    await expect(page.getByRole("heading", { name: game.name }).first()).toBeVisible();

    const link = page
      .locator(`a[href="${game.path}"]`)
      .filter({ hasText: "查看遊戲詳情" })
      .first();
    await expect(link).toBeVisible();
    await expect(link).toHaveAccessibleName(/查看遊戲詳情/);
  }

  const historyLink = page.locator('a[aria-label="開啟歷史開獎查詢"]').first();
  await expect(historyLink).toBeVisible();
  await expect(historyLink).toHaveAccessibleName("開啟歷史開獎查詢");

  const trendsLink = page.locator('a[aria-label="開啟歷史統計趨勢探索"]').first();
  await expect(trendsLink).toBeVisible();
  await expect(trendsLink).toHaveAccessibleName("開啟歷史統計趨勢探索");

  await expect(
    page.getByRole("link", { name: "查看今日推薦展示" }).first(),
  ).toBeVisible();
  await expect(page.locator('a[href="/recommendations/today"]').first()).toBeVisible();
  await expect(page.locator('a[href="/pricing"]').first()).toBeVisible();
  await expect(page.getByLabel("MVP Demo 導覽")).toBeVisible();

  await assertComplianceCopy(page);
  await assertStatusTextVisible(page);
  await assertForbiddenWordingAbsent(page);
  await assertStackTraceAbsent(page);
});

test("public read-only routes expose safe metadata and accessibility basics", async ({
  page,
}) => {
  for (const route of publicRouteMetadata) {
    await page.goto(route.path);
    await assertRouteReady(page, route.path);

    await expect(page).toHaveTitle(route.title);
    await expect(page.locator('head meta[name="description"]')).toHaveAttribute(
      "content",
      route.description,
    );

    expect(await page.locator("h1").count()).toBeGreaterThanOrEqual(1);
    await expect(page.locator("main").last()).toBeVisible();
    await assertSiteNavigationAccessible(page);
    await assertComplianceCopy(page);
    await assertSafeMetadata(page);
    await assertForbiddenWordingAbsent(page);
    await assertStackTraceAbsent(page);
  }
});

test("sitemap exposes only public read-only routes", async ({ request }) => {
  const response = await request.get("/sitemap.xml");
  expect(response.ok()).toBeTruthy();

  const sitemap = await response.text();
  const expectedPaths = [
    "/",
    "/games/lotto649",
    "/games/super-lotto638",
    "/games/daily-cash",
    "/history",
    "/trends",
    "/recommendations/today",
    "/pricing",
  ];

  for (const path of expectedPaths) {
    expect(sitemap).toContain(path);
  }

  for (const forbiddenPath of [
    "/dashboard",
    "/api",
    "/admin",
    "/member",
    "/recommendations/me",
    "/check",
    "/result",
  ]) {
    expect(sitemap).not.toContain(forbiddenPath);
  }

  assertSafeText(sitemap);
});

test("robots keeps non-public and owner-scoped paths out of crawl scope", async ({
  request,
}) => {
  const response = await request.get("/robots.txt");
  expect(response.ok()).toBeTruthy();

  const robots = await response.text();

  for (const allowedPath of [
    "/",
    "/games/",
    "/history",
    "/trends",
    "/recommendations/today",
    "/pricing",
  ]) {
    expect(robots).toContain(`Allow: ${allowedPath}`);
  }

  for (const disallowedPath of [
    "/dashboard/",
    "/api/",
    "/admin/",
    "/member/",
    "/recommendations/me",
    "/recommendations/result",
  ]) {
    expect(robots).toContain(`Disallow: ${disallowedPath}`);
  }

  expect(robots).toContain("Sitemap:");
  assertSafeText(robots);
});

for (const game of gameRoutes) {
  test(`${game.name} detail route renders read-only data sections safely`, async ({
    page,
  }) => {
    await page.goto(game.path);

    await expect(page.getByRole("heading", { level: 1, name: game.name })).toBeVisible();
    await expect(page.locator("main").last()).toBeVisible();
    await expect(page.getByText(game.code).first()).toBeVisible();

    await expect(page.getByText("遊戲規則").first()).toBeVisible();
    await expect(page.getByRole("heading", { name: "最新一期摘要" })).toBeVisible();
    await expect(page.getByRole("heading", { name: "近期開獎紀錄" })).toBeVisible();
    await expect(
      page.getByRole("heading", { name: "歷史頻率統計與遺漏期數觀察" }),
    ).toBeVisible();

    const historyExplorerLink = page
      .locator(`a[href="/history?game=${game.code}"]`)
      .first();
    await expect(historyExplorerLink).toBeVisible();
    await expect(historyExplorerLink).toHaveAccessibleName(/開啟.+歷史開獎查詢/);

    const trendExplorerLink = page
      .locator(`a[href="/trends?game=${game.code}"]`)
      .first();
    await expect(trendExplorerLink).toBeVisible();
    await expect(trendExplorerLink).toHaveAccessibleName(/開啟.+歷史統計趨勢/);

    await assertDrawHistoryControls(page);
    await assertTrendLabels(page);
    await assertComplianceCopy(page);
    await assertStatusTextVisible(page);
    await assertForbiddenWordingAbsent(page);
    await assertStackTraceAbsent(page);
  });
}

test("game detail draw history controls update read-only query state safely", async ({
  page,
}) => {
  await page.goto("/games/lotto649");

  await assertDrawHistoryControls(page);
  await page.getByRole("link", { name: "10 期" }).click();
  await expect(page).toHaveURL(/drawLimit=10/);
  await expect(page.getByText("目前檢視：最近 10 期 / 詳細模式")).toBeVisible();
  await expect(page.getByRole("heading", { name: "近期開獎紀錄" })).toBeVisible();
  await assertDrawHistorySafeState(page);

  const compactModeLink = page
    .locator('a[href*="historyView=compact"]')
    .filter({ hasText: "精簡模式" })
    .first();
  await compactModeLink.scrollIntoViewIfNeeded();
  await compactModeLink.click();
  await expect(page).toHaveURL(/historyView=compact/);
  await expect(page.getByText("目前檢視：最近 10 期 / 精簡模式")).toBeVisible();
  await expect(page.getByRole("heading", { name: "近期開獎紀錄" })).toBeVisible();
  await assertDrawHistorySafeState(page);
  await assertForbiddenWordingAbsent(page);
  await assertStackTraceAbsent(page);
});

test("game detail invalid query params fall back to safe defaults", async ({ page }) => {
  await page.goto("/games/lotto649?drawLimit=abc&historyView=unknown");

  await expect(page.getByRole("heading", { level: 1, name: "大樂透" })).toBeVisible();
  await expect(page.getByText("目前檢視：最近 20 期 / 詳細模式")).toBeVisible();
  await expect(page.getByRole("link", { name: "20 期" })).toHaveAttribute(
    "aria-current",
    "true",
  );
  await expect(page.getByRole("link", { name: "詳細模式" })).toHaveAttribute(
    "aria-current",
    "true",
  );
  await assertDrawHistorySafeState(page);
  await assertTrendLabels(page);
  await assertForbiddenWordingAbsent(page);
  await assertStackTraceAbsent(page);
});

test("game detail draw history controls are usable on mobile", async ({ page }) => {
  await page.setViewportSize({ height: 1100, width: 390 });
  await page.goto("/games/daily-cash?drawLimit=50&historyView=detailed");

  await expect(page.getByRole("heading", { level: 1, name: "今彩 539" })).toBeVisible();
  await assertDrawHistoryControls(page);
  await assertNoHorizontalOverflow(page);

  const compactModeLink = page
    .locator('a[href*="historyView=compact"]')
    .filter({ hasText: "精簡模式" })
    .first();
  await compactModeLink.scrollIntoViewIfNeeded();
  await compactModeLink.click();
  await expect(page).toHaveURL(/historyView=compact/);
  await expect(page.getByText("目前檢視：最近 50 期 / 精簡模式")).toBeVisible();
  await assertDrawHistorySafeState(page);
  await assertNoHorizontalOverflow(page);
  await assertForbiddenWordingAbsent(page);
  await assertStackTraceAbsent(page);
});

test("unknown game route renders a safe not-found page", async ({ page }) => {
  await page.goto("/games/not-a-game");

  await expect(page.getByRole("heading", { level: 1, name: "找不到這個頁面" })).toBeVisible();
  await expect(page.locator("main").last()).toBeVisible();
  await expect(page.getByRole("link", { name: "回到首頁" })).toBeVisible();

  await assertStackTraceAbsent(page);
});

test("today recommendation demo route renders safe demo samples", async ({
  page,
}) => {
  await page.goto("/recommendations/today");

  await assertTodayRecommendationDemo(page);
});

test("today recommendation demo route is usable on mobile", async ({ page }) => {
  await page.setViewportSize({ height: 1200, width: 390 });
  await page.goto("/recommendations/today");

  await assertTodayRecommendationDemo(page);
  await assertNoHorizontalOverflow(page);
});

test("pricing route renders plan showcase without checkout", async ({ page }) => {
  await page.goto("/pricing");

  await assertPricingDemo(page);
});

test("pricing route is usable on mobile", async ({ page }) => {
  await page.setViewportSize({ height: 1200, width: 390 });
  await page.goto("/pricing");

  await assertPricingDemo(page);
  await assertNoHorizontalOverflow(page);
});

test("history explorer route renders read-only controls and defaults safely", async ({
  page,
}) => {
  await page.goto("/history");

  await assertHistoryExplorer(page);
  await expect(
    page.getByText("目前檢視：大樂透 / 最近 20 期 / 詳細模式"),
  ).toBeVisible();
  await expect(page.getByRole("link", { exact: true, name: "大樂透" })).toHaveAttribute(
    "aria-current",
    "true",
  );
  await expect(page.getByRole("link", { name: "20 期" })).toHaveAttribute(
    "aria-current",
    "true",
  );
  await expect(page.getByRole("link", { name: "詳細模式" })).toHaveAttribute(
    "aria-current",
    "true",
  );
  await assertHistoryExplorerSafeState(page);
});

test("history explorer query controls switch games, limits, and display mode", async ({
  page,
}) => {
  await page.goto("/history");
  await assertHistoryExplorer(page);

  await page.getByRole("link", { exact: true, name: "威力彩" }).click();
  await expect(page).toHaveURL(/game=super-lotto638/);
  await expect(
    page.getByText(/目前檢視：威力彩 \/ 最近 20 期 \/ 詳細模式/),
  ).toBeVisible();
  await assertHistoryExplorerSafeState(page);

  await page.getByRole("link", { name: "50 期" }).click();
  await expect(page).toHaveURL(/limit=50/);
  await expect(
    page.getByText(/目前檢視：威力彩 \/ 最近 50 期 \/ 詳細模式/),
  ).toBeVisible();
  await assertHistoryExplorerSafeState(page);

  const compactModeLink = page.getByRole("link", { name: "精簡模式" });
  await compactModeLink.scrollIntoViewIfNeeded();
  await compactModeLink.click();
  await expect(page).toHaveURL(/view=compact/);
  await expect(
    page.getByText(/目前檢視：威力彩 \/ 最近 50 期 \/ 精簡模式/),
  ).toBeVisible();
  await assertHistoryExplorerSafeState(page);

  await page.getByRole("link", { name: "10 期" }).click();
  await expect(page).toHaveURL(/limit=10/);
  await expect(page.getByText(/最近 10 期/).first()).toBeVisible();
  await assertForbiddenWordingAbsent(page);
  await assertStackTraceAbsent(page);
});

test("history explorer invalid query params fall back without stack traces", async ({
  page,
}) => {
  await page.goto("/history?game=unsupported&limit=999&view=grid&q=test");

  await assertHistoryExplorer(page);
  await expect(
    page.getByText("目前檢視：大樂透 / 最近 20 期 / 詳細模式"),
  ).toBeVisible();
  await expect(page.getByText("部分網址參數無效").first()).toBeVisible();
  await expect(page.getByRole("link", { exact: true, name: "大樂透" })).toHaveAttribute(
    "aria-current",
    "true",
  );
  await expect(page.getByRole("link", { name: "20 期" })).toHaveAttribute(
    "aria-current",
    "true",
  );
  await expect(page.getByRole("link", { name: "詳細模式" })).toHaveAttribute(
    "aria-current",
    "true",
  );
  await assertHistoryExplorerSafeState(page);
  await assertForbiddenWordingAbsent(page);
  await assertStackTraceAbsent(page);
});

test("history explorer client-side filter is limited to loaded rows", async ({
  page,
}) => {
  await page.goto("/history?game=daily-cash&limit=50&view=compact");
  await assertHistoryExplorer(page);

  await page.getByLabel("篩選已載入資料").fill("2024");
  await page.getByRole("button", { name: "套用" }).click();

  await expect(page).toHaveURL(/q=2024/);
  await expect(page.getByText("目前篩選的是已載入資料").first()).toBeVisible();
  await expect(page.getByText(/符合 \d+ 筆/).first()).toBeVisible();
  await assertHistoryExplorerSafeState(page);
  await assertForbiddenWordingAbsent(page);
  await assertStackTraceAbsent(page);
});

test("history explorer controls are usable on mobile", async ({ page }) => {
  await page.setViewportSize({ height: 1200, width: 390 });
  await page.goto("/history?game=super-lotto638&limit=50&view=detailed&q=01");

  await assertHistoryExplorer(page);
  await assertNoHorizontalOverflow(page);

  const compactModeLink = page
    .locator('a[href*="view=compact"]')
    .filter({ hasText: "精簡模式" })
    .first();
  await compactModeLink.scrollIntoViewIfNeeded();
  await compactModeLink.click();
  await expect(page).toHaveURL(/view=compact/);
  await assertHistoryExplorerSafeState(page);
  await assertNoHorizontalOverflow(page);
  await assertForbiddenWordingAbsent(page);
  await assertStackTraceAbsent(page);
});

test("trend explorer route renders read-only controls and defaults safely", async ({
  page,
}) => {
  await page.goto("/trends");

  await assertTrendExplorer(page);
  await expect(
    page.getByText("目前檢視：大樂透 / 最近 60 期 / Top 8 / 摘要模式"),
  ).toBeVisible();
  await expect(page.getByRole("link", { exact: true, name: "大樂透" })).toHaveAttribute(
    "aria-current",
    "true",
  );
  await expect(page.getByRole("link", { name: "60 期" })).toHaveAttribute(
    "aria-current",
    "true",
  );
  await expect(page.getByRole("link", { name: "Top 8" })).toHaveAttribute(
    "aria-current",
    "true",
  );
  await expect(page.getByRole("link", { name: "摘要模式" })).toHaveAttribute(
    "aria-current",
    "true",
  );
  await assertTrendExplorerSafeState(page);
});

test("trend explorer query controls switch games, windows, top count, and mode", async ({
  page,
}) => {
  await page.goto("/trends");
  await assertTrendExplorer(page);

  await page.getByRole("link", { exact: true, name: "威力彩" }).click();
  await expect(page).toHaveURL(/game=super-lotto638/);
  await expect(
    page.getByText(/目前檢視：威力彩 \/ 最近 60 期 \/ Top 8 \/ 摘要模式/),
  ).toBeVisible();
  await assertTrendExplorerSafeState(page);

  await page.getByRole("link", { name: "100 期" }).click();
  await expect(page).toHaveURL(/limit=100/);
  await expect(
    page.getByText(/目前檢視：威力彩 \/ 最近 100 期 \/ Top 8 \/ 摘要模式/),
  ).toBeVisible();
  await assertTrendExplorerSafeState(page);

  await page.getByRole("link", { name: "Top 10" }).click();
  await expect(page).toHaveURL(/top=10/);
  await expect(
    page.getByText(/目前檢視：威力彩 \/ 最近 100 期 \/ Top 10 \/ 摘要模式/),
  ).toBeVisible();
  await assertTrendExplorerSafeState(page);

  await expect(
    page.getByText(/目前檢視：威力彩 \/ 最近 100 期 \/ Top 10 \/ 摘要模式/),
  ).toBeVisible();
  const detailedModeLink = page
    .locator('[aria-label="歷史統計查詢設定"]')
    .last()
    .locator('a[href*="view=detailed"]')
    .filter({ hasText: "詳細模式" })
    .first();
  await expect(detailedModeLink).toHaveAttribute("href", /view=detailed/);
  await detailedModeLink.scrollIntoViewIfNeeded();
  await detailedModeLink.click();
  await expect(page).toHaveURL(/view=detailed/);
  await expect(
    page.getByText(/目前檢視：威力彩 \/ 最近 100 期 \/ Top 10 \/ 詳細模式/),
  ).toBeVisible();
  await expect(page.getByRole("heading", { name: "主號統計明細" })).toBeVisible();
  await expect(page.getByLabel("主號統計明細表")).toBeVisible();
  await assertForbiddenWordingAbsent(page);
  await assertStackTraceAbsent(page);
});

test("trend explorer invalid query params fall back without stack traces", async ({
  page,
}) => {
  await page.goto("/trends?game=unsupported&limit=999&top=99&view=chart");

  await assertTrendExplorer(page);
  await expect(
    page.getByText("目前檢視：大樂透 / 最近 60 期 / Top 8 / 摘要模式"),
  ).toBeVisible();
  await expect(page.getByText("部分網址參數無效").first()).toBeVisible();
  await expect(page.getByRole("link", { exact: true, name: "大樂透" })).toHaveAttribute(
    "aria-current",
    "true",
  );
  await expect(page.getByRole("link", { name: "60 期" })).toHaveAttribute(
    "aria-current",
    "true",
  );
  await expect(page.getByRole("link", { name: "Top 8" })).toHaveAttribute(
    "aria-current",
    "true",
  );
  await expect(page.getByRole("link", { name: "摘要模式" })).toHaveAttribute(
    "aria-current",
    "true",
  );
  await assertTrendExplorerSafeState(page);
  await assertForbiddenWordingAbsent(page);
  await assertStackTraceAbsent(page);
});

test("trend explorer controls are usable on mobile", async ({ page }) => {
  await page.setViewportSize({ height: 1200, width: 390 });
  await page.goto("/trends?game=daily-cash&limit=30&top=6&view=summary");

  await assertTrendExplorer(page);
  await assertNoHorizontalOverflow(page);

  const detailedModeLink = page.getByRole("link", { name: "詳細模式" });
  await detailedModeLink.scrollIntoViewIfNeeded();
  await detailedModeLink.click();
  await expect(page).toHaveURL(/view=detailed/);
  await expect(
    page.getByText(/目前檢視：今彩 539 \/ 最近 30 期 \/ Top 6 \/ 詳細模式/),
  ).toBeVisible();
  await expect(page.getByRole("heading", { name: "主號統計明細" })).toBeVisible();
  await assertTrendExplorerSafeState(page);
  await assertNoHorizontalOverflow(page);
  await assertForbiddenWordingAbsent(page);
  await assertStackTraceAbsent(page);
});

for (const viewport of [
  { height: 1100, name: "desktop", width: 1440 },
  { height: 1100, name: "mobile", width: 390 },
] as const) {
  test(`read-only routes have no horizontal overflow on ${viewport.name}`, async ({
    page,
  }) => {
    await page.setViewportSize({ height: viewport.height, width: viewport.width });

    for (const route of responsiveRoutes) {
      await page.goto(route.path);
      await assertRouteReady(page, route.path);
      await expect(page.locator("main").last()).toBeVisible();
      await assertNoHorizontalOverflow(page);

      if (route.needsComplianceCopy) {
        await assertComplianceCopy(page);
      }

      await assertStackTraceAbsent(page);
    }
  });
}

async function assertComplianceCopy(page: Page) {
  await expect(page.getByText(/不保證中獎/).last()).toBeVisible();
  await expect(page.getByText(/年滿 18 歲/).last()).toBeVisible();
  await expect(page.getByText(/量力而為/).last()).toBeVisible();
}

async function assertTodayRecommendationDemo(page: Page) {
  await expect(page.getByRole("heading", { level: 1, name: /今日推薦/ })).toBeVisible();
  await expect(page.locator("main").last()).toBeVisible();
  await expect(page.getByText("Demo sample").first()).toBeVisible();
  await expect(page.getByText("展示資料").first()).toBeVisible();
  await expect(page.getByText("Demo Rules v0.1").first()).toBeVisible();
  await expect(page.getByLabel("今日推薦展示卡")).toBeVisible();

  for (const game of ["大樂透", "威力彩", "今彩 539"]) {
    await expect(page.getByRole("heading", { name: game })).toBeVisible();
  }

  expect(await page.locator(".recommendation-demo-card .number-ball").count()).toBeGreaterThan(
    15,
  );
  await expect(page.getByText(/不呼叫 POST \/api\/recommendations/)).toBeVisible();
  await assertComplianceCopy(page);
  await assertForbiddenWordingAbsent(page);
  await assertStackTraceAbsent(page);
}

async function assertPricingDemo(page: Page) {
  await expect(page.getByRole("heading", { level: 1, name: /Free \/ Premium/ })).toBeVisible();
  await expect(page.locator("main").last()).toBeVisible();
  await expect(page.getByText("MVP Demo").first()).toBeVisible();
  await expect(page.getByText("商業功能規劃中").first()).toBeVisible();
  await expect(page.getByRole("heading", { name: "Free", exact: true })).toBeVisible();
  await expect(page.getByRole("heading", { name: "Premium", exact: true })).toBeVisible();
  await expect(page.getByRole("heading", { name: "VIP / Future", exact: true })).toBeVisible();
  await expect(page.getByText("目前不提供彩券購買或投注服務")).toBeVisible();
  await expect(page.locator("form")).toHaveCount(0);
  await expect(page.getByRole("button", { name: /付款|結帳|訂閱|checkout/i })).toHaveCount(0);
  await assertComplianceCopy(page);
  await assertForbiddenWordingAbsent(page);
  await assertStackTraceAbsent(page);
}

async function assertSiteNavigationAccessible(page: Page) {
  await expect(page.locator('header[aria-label="主導覽"]')).toBeVisible();
  await expect(
    page.getByRole("link", { name: "Taiwan Jackpot Genius 首頁" }),
  ).toBeVisible();
  const primaryNav = page.getByRole("navigation", { name: "主要功能" });
  await expect(primaryNav).toBeVisible();

  for (const linkName of ["總覽", "遊戲", "歷史", "趨勢", "推薦", "方案", "提醒"]) {
    await expect(
      primaryNav.getByRole("link", { exact: true, name: linkName }),
    ).toBeVisible();
  }
}

async function assertSafeMetadata(page: Page) {
  const title = await page.title();
  const description =
    (await page.locator('head meta[name="description"]').getAttribute("content")) ?? "";

  assertSafeText(`${title}\n${description}`);
}

async function assertRouteReady(page: Page, path: string) {
  if (path === "/") {
    await expect(
      page.getByRole("heading", {
        level: 1,
        name: /台灣彩券\s*歷史資料分析\s*與統計推薦平台/,
      }),
    ).toBeVisible();
    return;
  }

  if (path.startsWith("/history")) {
    await expect(page.getByRole("heading", { level: 1, name: "歷史開獎紀錄" })).toBeVisible();
    return;
  }

  if (path.startsWith("/trends")) {
    await expect(page.getByRole("heading", { level: 1, name: "歷史統計趨勢" })).toBeVisible();
    return;
  }

  if (path === "/recommendations/today") {
    await expect(page.getByRole("heading", { level: 1, name: /今日推薦/ })).toBeVisible();
    return;
  }

  if (path === "/pricing") {
    await expect(page.getByRole("heading", { level: 1, name: /Free \/ Premium/ })).toBeVisible();
    return;
  }

  const game = gameRoutes.find((route) => route.path === path);

  if (game) {
    await expect(page.getByRole("heading", { level: 1, name: game.name })).toBeVisible();
    return;
  }

  await expect(page.getByRole("heading", { level: 1, name: "找不到這個頁面" })).toBeVisible();
}

async function assertForbiddenWordingAbsent(page: Page) {
  const pageText = await page.locator("body").innerText();

  assertSafeText(pageText);
}

function assertSafeText(text: string) {
  const normalizedText = text
    .replaceAll("不保證中獎", "")
    .replaceAll("不保證", "");

  expect(normalizedText).not.toMatch(forbiddenWordingPattern);
}

async function assertNoHorizontalOverflow(page: Page) {
  const dimensions = await page.evaluate(() => {
    const documentElement = document.documentElement;
    const body = document.body;

    return {
      bodyScrollWidth: body.scrollWidth,
      documentScrollWidth: documentElement.scrollWidth,
      innerWidth: window.innerWidth,
    };
  });

  const widestContent = Math.max(
    dimensions.bodyScrollWidth,
    dimensions.documentScrollWidth,
  );

  expect(widestContent).toBeLessThanOrEqual(dimensions.innerWidth + 1);
}

async function assertDrawHistoryControls(page: Page) {
  await expect(page.locator('[aria-label="開獎紀錄顯示設定"]')).toBeVisible();
  await expect(page.getByText("顯示期數")).toBeVisible();
  await expect(page.getByRole("link", { name: "10 期" })).toBeVisible();
  await expect(page.getByRole("link", { name: "20 期" })).toBeVisible();
  await expect(page.getByRole("link", { name: "50 期" })).toBeVisible();
  await expect(page.getByText("檢視模式")).toBeVisible();
  await expect(page.getByRole("link", { name: "詳細模式" })).toBeVisible();
  await expect(page.getByRole("link", { name: "精簡模式" })).toBeVisible();
}

async function assertDrawHistorySafeState(page: Page) {
  await expect(
    page
      .getByText(/近期開獎已載入|近期開獎讀取失敗|尚無近期開獎|歷史紀錄/)
      .first(),
  ).toBeVisible();
}

async function assertHistoryExplorer(page: Page) {
  await expect(page.getByRole("heading", { level: 1, name: "歷史開獎紀錄" })).toBeVisible();
  await expect(page.locator("main").last()).toBeVisible();
  await expect(page.getByLabel("歷史開獎查詢設定")).toBeVisible();
  await expect(page.getByText("近期開獎資料").first()).toBeVisible();
  await expect(page.getByRole("link", { exact: true, name: "大樂透" })).toBeVisible();
  await expect(page.getByRole("link", { exact: true, name: "威力彩" })).toBeVisible();
  await expect(page.getByRole("link", { exact: true, name: "今彩 539" })).toBeVisible();
  await expect(page.getByRole("link", { name: "10 期" })).toBeVisible();
  await expect(page.getByRole("link", { name: "20 期" })).toBeVisible();
  await expect(page.getByRole("link", { name: "50 期" })).toBeVisible();
  await expect(page.getByRole("link", { name: "詳細模式" })).toBeVisible();
  await expect(page.getByRole("link", { name: "精簡模式" })).toBeVisible();
  await expect(page.getByLabel("篩選已載入資料")).toBeVisible();
  await expect(page.getByText("目前篩選的是已載入資料").first()).toBeVisible();
  await expect(page.getByLabel("歷史查詢摘要")).toBeVisible();
  await expect(page.locator('a[href^="/trends?game="]').first()).toBeVisible();
  await expect(page.getByText(/只讀取公開歷史開獎端點/).first()).toBeVisible();
  await assertComplianceCopy(page);
  await assertForbiddenWordingAbsent(page);
  await assertStackTraceAbsent(page);
}

async function assertHistoryExplorerSafeState(page: Page) {
  await expect(
    page
      .getByText(
        /近期開獎資料已載入|近期開獎讀取失敗|尚無近期開獎資料|沒有符合篩選的已載入資料|已套用安全預設值/,
      )
      .first(),
  ).toBeVisible();
}

async function assertTrendExplorer(page: Page) {
  await expect(page.getByRole("heading", { level: 1, name: "歷史統計趨勢" })).toBeVisible();
  await expect(page.locator("main").last()).toBeVisible();
  await expect(page.getByLabel("歷史統計查詢設定")).toBeVisible();
  await expect(
    page.getByRole("heading", { name: "歷史頻率統計與遺漏期數觀察" }),
  ).toBeVisible();
  await expect(page.getByRole("link", { exact: true, name: "大樂透" })).toBeVisible();
  await expect(page.getByRole("link", { exact: true, name: "威力彩" })).toBeVisible();
  await expect(page.getByRole("link", { exact: true, name: "今彩 539" })).toBeVisible();
  await expect(page.getByRole("link", { name: "30 期" })).toBeVisible();
  await expect(page.getByRole("link", { name: "60 期" })).toBeVisible();
  await expect(page.getByRole("link", { name: "100 期" })).toBeVisible();
  await expect(page.getByRole("link", { name: "Top 6" })).toBeVisible();
  await expect(page.getByRole("link", { name: "Top 8" })).toBeVisible();
  await expect(page.getByRole("link", { name: "Top 10" })).toBeVisible();
  await expect(page.getByRole("link", { name: "摘要模式" })).toBeVisible();
  await expect(page.getByRole("link", { name: "詳細模式" })).toBeVisible();
  await expect(page.getByLabel("趨勢查詢摘要")).toBeVisible();
  await expect(page.getByLabel("趨勢探索主號歷史統計視覺化")).toBeVisible();
  await expect(page.getByLabel("歷史統計資料摘要")).toBeVisible();
  await expect(page.getByText("歷史高頻號").first()).toBeVisible();
  await expect(page.getByText("歷史低頻號").first()).toBeVisible();
  await expect(page.getByText("遺漏期數觀察").first()).toBeVisible();
  await expect(page.getByText("歷史頻率統計").first()).toBeVisible();
  await expect(page.getByText("出現次數").first()).toBeVisible();
  await expect(page.getByText("出現率").first()).toBeVisible();
  await expect(page.getByText(/最近 (30|60|100) 期/).first()).toBeVisible();
  await expect(page.locator('[aria-label^="資料視窗：最近 "]').first()).toBeVisible();
  await expect(page.getByText(/只讀取公開統計端點/).first()).toBeVisible();
  await expect(page.getByText(/統計只描述已匯入的歷史資料|不代表未來開獎判斷/).first()).toBeVisible();
  await assertComplianceCopy(page);
  await assertForbiddenWordingAbsent(page);
  await assertStackTraceAbsent(page);
}

async function assertTrendExplorerSafeState(page: Page) {
  await expect(
    page
      .getByText(
        /統計摘要已載入|統計讀取失敗|尚無統計資料|統計摘要部分可用|已套用安全預設值/,
      )
      .first(),
  ).toBeVisible();
}

async function assertTrendLabels(page: Page) {
  await expect(
    page.getByRole("heading", { name: "歷史頻率統計與遺漏期數觀察" }),
  ).toBeVisible();
  await expect(page.getByRole("heading", { name: "歷史資料摘要" })).toBeVisible();
  await expect(page.getByLabel("歷史統計資料摘要")).toBeVisible();
  await expect(page.getByLabel("主號歷史統計視覺化")).toBeVisible();
  await expect(page.getByText("最近 60 期").first()).toBeVisible();
  await expect(page.locator('[aria-label="資料視窗：最近 60 期"]').first()).toBeVisible();
  await expect(page.getByText("資料視窗").first()).toBeVisible();
  await expect(page.getByText("歷史高頻號").first()).toBeVisible();
  await expect(page.getByText("歷史低頻號").first()).toBeVisible();
  await expect(page.getByText("遺漏期數觀察").first()).toBeVisible();
  await expect(page.getByText("歷史頻率統計").first()).toBeVisible();
  await expect(page.getByText("出現次數").first()).toBeVisible();
  await expect(page.getByText("出現率").first()).toBeVisible();
  await expect(page.getByText(/歷史視窗|已匯入資料/).first()).toBeVisible();
  await expect(
    page
      .getByText(/統計摘要只描述|統計讀取失敗|尚無統計資料|統計端點已回應/)
      .first(),
  ).toBeVisible();
}

async function assertStackTraceAbsent(page: Page) {
  const pageText = await page.locator("body").innerText();

  expect(pageText).not.toMatch(stackTracePattern);
}

async function assertStatusTextVisible(page: Page) {
  await expect(page.getByText(/READY|PARTIAL|EMPTY|ERROR|FALLBACK/).first()).toBeVisible();
}
