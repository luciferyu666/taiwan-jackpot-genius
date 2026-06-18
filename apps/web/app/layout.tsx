import type { Metadata } from "next";
import type { ReactNode } from "react";

import "./globals.css";

export const metadata: Metadata = {
  applicationName: "Taiwan Jackpot Genius",
  metadataBase: new URL("https://taiwan-jackpot-genius.local"),
  title: {
    default: "Taiwan Jackpot Genius | 台灣彩券歷史資料分析與理性投注提醒",
    template: "%s | Taiwan Jackpot Genius",
  },
  description:
    "台灣彩券歷史資料分析、統計趨勢、歷史開獎資料與理性投注提醒；推薦與統計僅供參考，不保證中獎。",
  robots: {
    follow: true,
    index: true,
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: ReactNode;
}>) {
  return (
    <html lang="zh-Hant-TW">
      <head>
        <meta name="color-scheme" content="light" />
      </head>
      <body>{children}</body>
    </html>
  );
}
