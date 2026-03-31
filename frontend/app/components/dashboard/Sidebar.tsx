"use client";

import React from 'react';

interface SidebarProps {
  activeUnit: string;
  setActiveUnit: (unit: string) => void;
  isAgentThinking?: boolean;
}

function brainStatus(
  name: "Sourcing Unit" | "Forensic Unit" | "Valuator Unit",
  activeUnit: string,
  isAgentThinking?: boolean
): string {
  if (!isAgentThinking) return "Ready";
  const map: Record<string, typeof name> = {
    origination: "Sourcing Unit",
    market: "Sourcing Unit",
    diligence: "Forensic Unit",
    valuation: "Valuator Unit",
  };
  return map[activeUnit] === name ? "Thinking.." : "Ready";
}

export const Sidebar: React.FC<SidebarProps> = ({ activeUnit, setActiveUnit, isAgentThinking }) => {
  const units = [
    { id: "origination", label: "Target Origination", icon: "🔍", desc: "Finding stealth alpha targets" },
    { id: "diligence", label: "Due Diligence", icon: "📄", desc: "Deep document extraction" },
    { id: "market", label: "Market Mapping", icon: "🗺️", desc: "Cluster & sentiment analysis" },
    { id: "valuation", label: "Deep Valuation", icon: "📈", desc: "Mathematical EBITDA scoring" },
  ];

  const brains = [
    { name: "Sourcing Unit" as const, status: brainStatus("Sourcing Unit", activeUnit, isAgentThinking) },
    { name: "Forensic Unit" as const, status: brainStatus("Forensic Unit", activeUnit, isAgentThinking) },
    { name: "Valuator Unit" as const, status: brainStatus("Valuator Unit", activeUnit, isAgentThinking) },
  ];

  return (
    <aside className="fixed left-0 top-0 h-screen w-64 border-r border-white/5 bg-[#09090b] p-6 flex flex-col gap-8 z-50">
      {/* Brand Header */}
      <div className="flex items-center gap-3">
        <div className="w-8 h-8 rounded-lg bg-teal-600 shadow-[0_0_15px_rgba(13,148,136,0.3)] flex items-center justify-center font-bold text-white">D</div>
        <span className="text-xl font-bold tracking-tight text-white">DeepTree</span>
      </div>

      {/* Main Units */}
      <nav className="flex flex-col gap-1 flex-1">
        <div className="text-[10px] uppercase font-bold text-zinc-500 tracking-[0.1em] mb-4">Neural Navigator</div>
        {units.map((unit) => (
          <button
            key={unit.id}
            type="button"
            onClick={() => setActiveUnit(unit.id)}
            className={`w-full text-left flex items-center gap-3 p-3 rounded-xl cursor-pointer transition-all duration-200 group ${
              activeUnit === unit.id 
              ? 'bg-teal-500/10 text-teal-400 border border-teal-500/20' 
              : 'text-zinc-500 hover:text-white hover:bg-white/5 border border-transparent'
            }`}
          >
            <span className="text-lg">{unit.icon}</span>
            <div className="flex flex-col">
              <span className="text-sm font-semibold">{unit.label}</span>
              <span className="text-[10px] opacity-60 group-hover:opacity-80 transition-opacity">{unit.desc}</span>
            </div>
          </button>
        ))}
      </nav>

      {/* Brain Status Terminal */}
      <div className="p-4 rounded-xl bg-black/40 border border-white/5">
        <div className="text-[10px] uppercase font-bold text-zinc-500 tracking-[0.1em] mb-4">Unit Status</div>
        <div className="flex flex-col gap-3">
          {brains.map((brain, idx) => (
            <div key={idx} className="flex justify-between items-center text-[11px]">
              <span className="text-zinc-400 font-medium">{brain.name}</span>
              <div className="flex items-center gap-2">
                <span className={`w-1 h-1 rounded-full ${brain.status === "Ready" ? 'bg-teal-500' : 'bg-emerald-400 animate-pulse'}`} />
                <span className={brain.status === "Ready" ? 'text-zinc-600' : 'text-emerald-400'}>{brain.status}</span>
              </div>
            </div>
          ))}
        </div>
      </div>
    </aside>
  );
};
