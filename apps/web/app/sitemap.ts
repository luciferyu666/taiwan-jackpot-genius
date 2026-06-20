import type { MetadataRoute } from "next";

import { GAME_DETAIL_ROUTE_CODES } from "@/src/lib/game-detail-data";

const siteUrl = new URL("https://taiwan-jackpot-genius.local");
const lastModified = new Date("2026-06-19T00:00:00.000+08:00");

const publicReadOnlyRoutes = [
  "/",
  ...GAME_DETAIL_ROUTE_CODES.map((code) => `/games/${code}`),
  "/history",
  "/trends",
  "/recommendations/today",
  "/pricing",
] as const;

export default function sitemap(): MetadataRoute.Sitemap {
  return publicReadOnlyRoutes.map((path) => ({
    changeFrequency: path === "/" ? "daily" : "weekly",
    lastModified,
    priority: path === "/" ? 1 : 0.8,
    url: new URL(path, siteUrl).toString(),
  }));
}
