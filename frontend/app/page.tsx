"use client";

import { DashboardContainer } from './components/dashboard/DashboardContainer';

/**
 * 🌲 DeepTree Intelligence Hub
 * Production Entry Point
 */
export default function Home() {
  return (
    <main className="min-h-screen bg-[#f8fafc]">
      <DashboardContainer />
    </main>
  );
}
