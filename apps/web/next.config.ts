import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  reactStrictMode: true,
  transpilePackages: ["@taiwan-jackpot-genius/shared"],
  async redirects() {
    return [
      {
        source: "/member/recommendations",
        destination: "/dashboard/recommendations",
        permanent: true,
      },
    ];
  },
};

export default nextConfig;
