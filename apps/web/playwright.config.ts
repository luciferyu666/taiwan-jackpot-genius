import { defineConfig } from "@playwright/test";
import type { PlaywrightTestConfig } from "@playwright/test";

const port = process.env.E2E_PORT ?? "13001";
const baseURL = process.env.E2E_BASE_URL ?? `http://127.0.0.1:${port}`;

const config: PlaywrightTestConfig = {
  testDir: "./e2e",
  timeout: 60_000,
  expect: {
    timeout: 10_000,
  },
  fullyParallel: false,
  workers: 1,
  reporter: [["list"]],
  use: {
    baseURL,
    channel: "chrome",
    screenshot: "only-on-failure",
    trace: "retain-on-failure",
  },
};

if (!process.env.E2E_BASE_URL) {
  config.webServer = {
    command: `npm run build && npx next start --hostname 127.0.0.1 --port ${port}`,
    env: {
      NEXT_PUBLIC_API_BASE_URL:
        process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://127.0.0.1:18080",
    },
    reuseExistingServer: process.env.E2E_REUSE_SERVER === "1",
    timeout: 120_000,
    url: baseURL,
  };
}

export default defineConfig(config);
