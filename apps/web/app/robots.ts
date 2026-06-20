import type { MetadataRoute } from "next";

const siteUrl = new URL("https://taiwan-jackpot-genius.local");

export default function robots(): MetadataRoute.Robots {
  return {
    rules: {
      allow: ["/", "/games/", "/history", "/trends", "/recommendations/today", "/pricing"],
      disallow: [
        "/dashboard/",
        "/api/",
        "/admin/",
        "/member/",
        "/recommendations/me",
        "/recommendations/result",
      ],
      userAgent: "*",
    },
    sitemap: new URL("/sitemap.xml", siteUrl).toString(),
  };
}
