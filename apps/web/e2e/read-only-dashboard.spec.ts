import { expect, test, type Page } from "@playwright/test";

const gameRoutes = [
  { code: "lotto649", name: "大樂透", path: "/games/lotto649" },
  { code: "super-lotto638", name: "威力彩", path: "/games/super-lotto638" },
  { code: "daily-cash", name: "今彩 539", path: "/games/daily-cash" },
] as const;

const responsiveRoutes = [
  { needsComplianceCopy: true, path: "/" },
  ...gameRoutes.map((game) => ({ needsComplianceCopy: true, path: game.path })),
  { needsComplianceCopy: false, path: "/games/not-a-game" },
] as const;

const forbiddenWordingPattern = /必中|保證|精準預測|破解|穩賺|補償效應/;
const stackTracePattern =
  /Unhandled Runtime Error|Stack trace|Traceback|webpack-internal|node_modules|TypeError:/i;

test("homepage renders the read-only dashboard route safely", async ({ page }) => {
  await page.goto("/");

  await expect(page.getByRole("heading", { level: 1, name: /三款遊戲/ })).toBeVisible();
  await expect(page.locator("main").last()).toBeVisible();
  await expect(page.getByText("Taiwan Jackpot Genius").first()).toBeVisible();
  await expect(page.getByText("讀取型儀表板").first()).toBeVisible();

  for (const game of gameRoutes) {
    await expect(page.getByRole("heading", { name: game.name }).first()).toBeVisible();

    const link = page.locator(`a[href="${game.path}"]`).first();
    await expect(link).toBeVisible();
    await expect(link).toHaveAccessibleName(/查看遊戲詳情/);
  }

  await assertComplianceCopy(page);
  await assertStatusTextVisible(page);
  await assertForbiddenWordingAbsent(page);
  await assertStackTraceAbsent(page);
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
      page.getByRole("heading", { name: "熱門、冷門、頻率與遺漏期數" }),
    ).toBeVisible();

    await assertComplianceCopy(page);
    await assertStatusTextVisible(page);
    await assertForbiddenWordingAbsent(page);
    await assertStackTraceAbsent(page);
  });
}

test("unknown game route renders a safe not-found page", async ({ page }) => {
  await page.goto("/games/not-a-game");

  await expect(page.getByRole("heading", { level: 1, name: "找不到這個頁面" })).toBeVisible();
  await expect(page.locator("main").last()).toBeVisible();
  await expect(page.getByRole("link", { name: "回到首頁" })).toBeVisible();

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

async function assertRouteReady(page: Page, path: string) {
  if (path === "/") {
    await expect(page.getByRole("heading", { level: 1, name: /三款遊戲/ })).toBeVisible();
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
  const normalizedText = pageText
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

async function assertStackTraceAbsent(page: Page) {
  const pageText = await page.locator("body").innerText();

  expect(pageText).not.toMatch(stackTracePattern);
}

async function assertStatusTextVisible(page: Page) {
  await expect(page.getByText(/READY|PARTIAL|EMPTY|ERROR|FALLBACK/).first()).toBeVisible();
}
