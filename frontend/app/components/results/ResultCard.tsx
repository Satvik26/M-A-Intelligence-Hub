"use client";

import React from 'react';
import { CompanyResult } from '../../lib/types/agent';

interface ResultCardProps {
  company: CompanyResult;
  onSelect?: () => void;
}

export const ResultCard: React.FC<ResultCardProps> = ({ company, onSelect }) => {
  const getScoreColor = (score: number) => {
    if (score >= 80) return '#10b981'; 
    if (score >= 60) return '#f59e0b'; 
    return '#ef4444'; 
  };

  return (
    <div 
      onClick={onSelect}
      className="group bg-white border border-zinc-200 p-8 rounded-3xl cursor-pointer hover:border-teal-500/40 hover:shadow-2xl hover:shadow-teal-500/5 transition-all duration-500 flex flex-col gap-6"
    >
      <div className="flex justify-between items-start">
        <div className="flex gap-4 items-center">
          <div className="w-12 h-12 bg-slate-50 rounded-2xl flex items-center justify-center border border-slate-100 group-hover:bg-teal-50 transition-colors">
            🚀
          </div>
          <div className="flex flex-col">
            <h3 className="text-slate-900 font-black text-xl group-hover:text-teal-700 transition-colors tracking-tighter">{company.name}</h3>
            <div className="flex items-center gap-2">
               <span className="text-slate-400 text-[10px] font-bold uppercase tracking-widest">RANK: {company.market_cluster?.toUpperCase() || "ALPHA"}</span>
               <div className="h-1.5 w-1.5 rounded-full bg-emerald-500 animate-pulse" />
            </div>
          </div>
        </div>
        <div 
          className="text-4xl font-black tabular-nums tracking-tighter drop-shadow-sm"
          style={{ color: getScoreColor(company.score) }}
        >
          {company.score}<span className="text-[10px] uppercase align-top ml-1 font-bold opacity-30">% FIT</span>
        </div>
      </div>

      <div className="grid grid-cols-2 gap-px bg-slate-100 p-px rounded-2xl border border-slate-100 overflow-hidden shadow-inner">
        <div className="bg-white p-5 flex flex-col gap-1">
          <span className="text-[10px] text-slate-400 font-bold uppercase tracking-widest">Revenue Est.</span>
          <span className="text-slate-900 font-black text-lg tracking-tight">{company.revenue || "TBD"}</span>
        </div>
        <div className="bg-white p-5 flex flex-col gap-1 border-l border-slate-100">
          <span className="text-[10px] text-slate-400 font-bold uppercase tracking-widest">Growth Forecast</span>
          <span className="text-emerald-600 font-black text-lg tracking-tight">{company.growth || "15%+"}</span>
        </div>
      </div>

      <div className="flex flex-col gap-3">
         <span className="text-[10px] font-black text-slate-400 uppercase tracking-widest">Auditor Intelligence</span>
         <p className="text-slate-600 text-xs leading-relaxed line-clamp-4 font-medium italic">
           "{company.rationale}"
         </p>
      </div>

      <div className="mt-auto pt-6 border-t border-slate-50 flex flex-col gap-4 bg-slate-50/50 -mx-8 -mb-8 px-8 py-5 rounded-b-3xl">
         <div className="flex justify-between items-center">
            <div className="flex flex-col">
               <span className="text-[9px] text-slate-400 font-black uppercase tracking-widest">SIGNAL SOURCE</span>
               {/* 🔮 NO MORE HARDCODED INC42 FOR GLOBAL DEALS 🔮 */}
               <span className="text-[11px] font-bold text-teal-600 tracking-tight">
                  {company.data_source || "Global Intelligence Network"}
               </span>
            </div>
            <div className="text-right">
               <span className="text-[9px] text-slate-400 font-black uppercase tracking-widest">LEAD INVESTORS</span>
               <div className="text-[11px] font-bold text-slate-800 tracking-tight">{company.investors || "Confidential"}</div>
            </div>
         </div>
      </div>
    </div>
  );
};
