import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  reactStrictMode: true,
  transpilePackages: ["@taiwan-jackpot-genius/shared"],
};

export default nextConfig;
