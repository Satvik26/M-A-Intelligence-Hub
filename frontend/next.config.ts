import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Webpack dev: keep watches inside the app (helps when the repo lives under Downloads / iCloud)
  webpack: (config, { dev }) => {
    if (dev) {
      // Next defaults to cache.type "filesystem" (PackFileCacheStrategy). That snapshot step
      // often fails with spaces in the path (e.g. …/marketiing agent/…) or iCloud/Downloads.
      // Disable webpack disk cache in dev — slightly colder rebuilds, no pack errors.
      // eslint-disable-next-line @typescript-eslint/no-explicit-any
      (config as any).cache = false;
      if (config.experiments && "cache" in config.experiments) {
        delete (config.experiments as { cache?: unknown }).cache;
      }
      config.watchOptions = {
        ...config.watchOptions,
        poll: 1000,
        aggregateTimeout: 300,
        ignored: ["**/node_modules/**", "**/.git/**"],
      };
    }
    return config;
  },
};

export default nextConfig;
