"use client";

import React, { useState } from 'react';
import { Sidebar } from './Sidebar';
import { ResultCard } from '../results/ResultCard';
import { CompanyResult } from '../../lib/types/agent';
import { useAgent } from '../../lib/hooks/useAgent';

export const DashboardContainer: React.FC = () => {
  const [activeUnit, setActiveUnit] = useState('origination');
  const [query, setQuery] = useState('');
  const { loading, isThinking, history, error, screenTargets } = useAgent();
  const [selectedResult, setSelectedResult] = useState<CompanyResult | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (query && !loading) {
      await screenTargets(query, activeUnit);
    }
  };

  const renderCanvas = () => {
    if (loading) return (
      <div className="max-w-4xl mx-auto w-full text-center py-40 flex flex-col items-center gap-6 animate-pulse">
         <div className="text-5xl">🧠</div>
         <div className="flex flex-col gap-1">
            <h3 className="text-xl font-bold text-slate-900">Deploying {activeUnit.toUpperCase()} Unit...</h3>
            <p className="text-slate-500 text-sm">Orchestrating specialized global intelligence swarms.</p>
         </div>
      </div>
    );

    if (history.length === 0) return (
       <div className="max-w-2xl mx-auto w-full h-full flex flex-col items-center justify-center text-center opacity-30 pointer-events-none mt-40">
          <div className="text-6xl mb-6">🌎</div>
          <h3 className="text-2xl font-bold text-slate-900">Deep {activeUnit} Idle</h3>
          <p className="text-slate-500">Awaiting specialized investment thesis.</p>
       </div>
    );

    const latestResponse = history[0].response;

    switch (activeUnit) {
      case 'valuation':
        return (
          <div className="max-w-7xl mx-auto w-full flex flex-col animate-in">
             <div className="bg-white border border-slate-200 rounded-3xl overflow-hidden shadow-xl shadow-slate-200/50">
                <table className="w-full text-left text-sm">
                   <thead className="bg-slate-50/50 text-slate-400 font-bold uppercase text-[10px] tracking-widest border-b border-slate-100">
                      <tr>
                         <th className="px-8 py-6">Target Entity</th>
                         <th className="px-8 py-6">Revenue Global</th>
                         <th className="px-8 py-6">EBITDA Mult</th>
                         <th className="px-8 py-6">Audit Logic</th>
                      </tr>
                   </thead>
                   <tbody className="divide-y divide-slate-50">
                      {latestResponse.results.map((c, idx) => (
                        <tr key={idx} className="hover:bg-teal-50/30 transition-colors">
                           <td className="px-8 py-6 font-bold text-slate-900">{c.name}</td>
                           <td className="px-8 py-6 text-slate-600">{c.revenue || "N/A"}</td>
                           <td className="px-8 py-6 text-emerald-600 font-bold">{c.multiple || "N/A"}x</td>
                           <td className="px-8 py-6">
                              <span className="bg-teal-100 text-teal-700 px-3 py-1 rounded-full text-[10px] font-black uppercase tracking-tighter">
                                 {c.market_cluster?.toUpperCase() || "ALPHA"} RANK
                              </span>
                           </td>
                        </tr>
                      ))}
                   </tbody>
                </table>
             </div>
          </div>
        );

      case 'market': // 🗺️ DYNAMIC COMPETITIVE CLUSTERING 🗺️
        return (
          <div className="max-w-7xl mx-auto w-full grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 animate-in">
            {latestResponse.results.map((c, idx) => (
              <div key={idx} className="bg-white border border-slate-200 p-8 rounded-3xl shadow-sm hover:shadow-xl transition-all group">
                 <div className="flex justify-between items-start mb-6">
                    <div className="text-3xl">🗺️</div>
                    <div className="text-right">
                       <div className="text-[10px] font-black text-slate-300 uppercase">Sentiment Map</div>
                       <div className="text-emerald-500 font-black text-sm tracking-tighter">{c.market_cluster || "HIGH GROWTH"}</div>
                    </div>
                 </div>
                 <h4 className="font-black text-xl text-slate-900 mb-2 truncate">{c.name}</h4>
                 <div className="h-2 w-full bg-slate-100 rounded-full mb-6 overflow-hidden">
                    <div className="h-full bg-teal-500 rounded-full" style={{ width: `${c.score}%` }} />
                 </div>
                 <div className="flex flex-col gap-3 pt-4 border-t border-slate-50">
                    <div className="flex justify-between text-[11px] font-bold">
                       <span className="text-slate-400">DATA SIGNAL SOURCE</span>
                       <span className="text-slate-800">{c.data_source || "Global Intelligence"}</span>
                    </div>
                    <div className="flex justify-between text-[11px] font-bold border-t border-slate-50 pt-3">
                       <span className="text-slate-400">LEAD INVESTORS</span>
                       <span className="text-teal-600 truncate max-w-[120px]">{c.investors || "Confidential"}</span>
                    </div>
                 </div>
              </div>
            ))}
          </div>
        );

      case 'diligence': // 🦅 ADVANCED STRUCTURED AUDIT 🦅
        return (
          <div className="max-w-7xl mx-auto w-full grid grid-cols-1 gap-12 animate-in">
             {latestResponse.results.map((c, idx) => {
               // Logic to split the wall of text into structured segments
               const segments = c.rationale.split(/\d\.\s\*\*/).filter(s => s.trim().length > 0);
               
               return (
                 <div key={idx} className="bg-white border border-slate-200 rounded-[3rem] shadow-2xl shadow-slate-200/50 overflow-hidden flex flex-col">
                    <div className="bg-slate-900 p-12 text-white flex justify-between items-center">
                       <div className="flex flex-col gap-2">
                          <div className="text-[10px] font-black uppercase text-teal-400 tracking-[0.3em]">Institutional Verification</div>
                          <h4 className="font-black text-4xl tracking-tighter">DEEP {c.name.toUpperCase()} AUDIT</h4>
                       </div>
                       <div className="text-right">
                          <div className="text-[10px] font-bold text-slate-400 uppercase">Audit Status</div>
                          <div className="text-emerald-400 font-black text-xs tracking-widest bg-emerald-400/10 px-4 py-2 rounded-full border border-emerald-400/20 mt-2">VERIFIED AS-OF 2026</div>
                       </div>
                    </div>
                    
                    <div className="p-12 grid grid-cols-1 md:grid-cols-2 gap-8">
                       {/* FIRST SEGMENT (The Overview) */}
                       <div className="md:col-span-2 bg-slate-50 p-8 rounded-3xl border border-slate-100 text-slate-600 font-medium italic leading-relaxed text-sm">
                          "{segments[0]?.split('**')[0] || c.rationale}"
                       </div>

                       {/* DYNAMIC INSIGHT CARDS */}
                       {segments.slice(1).map((seg, sIdx) => {
                          const [title, ...body] = seg.split('**');
                          return (
                            <div key={sIdx} className="group hover:bg-teal-50/30 p-8 rounded-3xl border border-slate-100 transition-all">
                               <div className="flex items-center gap-3 mb-4">
                                  <div className="w-8 h-8 rounded-xl bg-teal-500/10 text-teal-600 flex items-center justify-center text-xs font-black">
                                     {sIdx + 1}
                                  </div>
                                  <span className="text-[11px] font-black uppercase text-slate-900 tracking-wider">
                                     {title.replace(':', '').trim()}
                                  </span>
                               </div>
                               <p className="text-slate-500 text-sm leading-relaxed font-medium">
                                  {body.join('**').replace(/^-/, '').trim()}
                               </p>
                            </div>
                          );
                       })}
                    </div>

                    <div className="bg-slate-50/50 p-8 border-t border-slate-100 flex justify-between items-center">
                       <div className="flex gap-4">
                          <span className="text-[10px] font-bold text-slate-400 bg-white px-4 py-2 rounded-xl border border-slate-100 uppercase tracking-widest">
                             ENTITY: {c.name}
                          </span>
                       </div>
                       <span className="text-[10px] font-black text-teal-600 uppercase tracking-tighter">
                          Authorized by DeepTree Multi-Agent Network
                       </span>
                    </div>
                 </div>
               );
             })}
          </div>
        );

      default:
        return (
          <div className="max-w-7xl mx-auto w-full grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 animate-in">
            {latestResponse.results.map((c, idx) => (
              <ResultCard key={idx} company={c} onSelect={() => setSelectedResult(c)} />
            ))}
          </div>
        );
    }
  };

  return (
    <div className="flex h-screen w-full bg-[#f8fafc] text-slate-800 overflow-hidden font-sans">
      <Sidebar activeUnit={activeUnit} setActiveUnit={setActiveUnit} isAgentThinking={isThinking} />
      <main className="flex-1 ml-64 p-10 flex flex-col gap-12 overflow-y-auto">
        <header className="max-w-4xl mx-auto w-full flex flex-col gap-8">
           {/* 🛡️ SOVEREIGN SHIELD: Policy Violation Alert 🛡️ */}
           {error && (
             <div className="max-w-2xl mx-auto w-full bg-red-50 border-2 border-red-100 p-8 rounded-[2rem] flex flex-col gap-4 animate-in slide-in-from-top-4 duration-500 shadow-xl shadow-red-900/5">
                <div className="flex items-center justify-between">
                   <div className="flex items-center gap-3">
                      <div className="text-3xl">🛡️</div>
                      <div className="text-[11px] font-black uppercase text-red-600 tracking-[0.2em]">Sovereign Shield: Compliance Refusal</div>
                   </div>
                   <span className="text-[10px] font-bold text-red-300 bg-white px-3 py-1 rounded-full border border-red-50">AUDIT CODE: #400-POLICY</span>
                </div>
                <p className="text-sm font-bold text-red-900 leading-relaxed bg-white/50 p-6 rounded-2xl border border-red-50 italic">
                   "{error}"
                </p>
                <div className="text-[10px] font-bold text-red-400 uppercase tracking-widest text-center pt-2">
                   This action has been logged for institutional safety compliance.
                </div>
             </div>
           )}
           <div className="flex justify-between items-end">
             <div className="flex flex-col gap-2">
                <div className="text-[11px] font-black uppercase text-teal-600 tracking-widest flex items-center gap-2">
                   <span className="w-1.5 h-1.5 rounded-full bg-teal-500 animate-pulse" />
                   {activeUnit.toUpperCase()} INTELLIGENCE UNIT
                </div>
                <h2 className="text-4xl font-extrabold text-slate-900 tracking-tight">Deep <span className="text-teal-600">Intelligence</span></h2>
             </div>
             {history.length > 0 && (
                <div className="flex gap-6 text-[11px] font-bold text-slate-400 uppercase tracking-wider bg-white px-6 py-3 rounded-2xl border border-slate-100 shadow-sm">
                   <div>Unit: <span className="text-slate-900">{activeUnit}</span></div>
                   <div>Status: <span className="text-teal-600 tracking-widest uppercase">SYDNEY/LON/NCR CLUSTER ACTIVE</span></div>
                </div>
             )}
           </div>
           <form onSubmit={handleSubmit} className="max-w-4xl mx-auto w-full group relative">
              <div className="bg-white/80 backdrop-blur-xl border border-slate-200 rounded-[2.5rem] shadow-2xl shadow-slate-200/40 p-2 transition-all focus-within:ring-8 focus-within:ring-teal-500/5 focus-within:border-teal-500/30 overflow-hidden">
                 <div className="relative px-6 pt-6 pb-2">
                    <textarea 
                      rows={Math.min(query.split('\n').length || 1, 6)}
                      value={query}
                      onChange={(e) => setQuery(e.target.value)}
                      placeholder={`Draft Investment Thesis or Institutional Target...`}
                      className="w-full bg-transparent text-slate-900 font-bold text-lg leading-relaxed placeholder:text-slate-300 outline-none resize-none min-h-[60px]"
                      disabled={loading}
                      onKeyDown={(e) => {
                        if (e.key === 'Enter' && !e.shiftKey) {
                          e.preventDefault();
                          handleSubmit(e);
                        }
                      }}
                    />
                 </div>
                 
                 {/* ⚙️ INSTITUTIONAL ACTION STRIP ⚙️ */}
                 <div className="bg-slate-50/50 border-t border-slate-100 px-6 py-4 flex items-center justify-between rounded-b-[2rem]">
                    <div className="flex items-center gap-6">
                       <div className="flex items-center gap-3">
                          <span className="text-xl opacity-40">🌐</span>
                          <span className="text-[10px] font-black text-slate-400 uppercase tracking-widest hidden sm:inline">Global Swarm Active</span>
                       </div>
                       {query && !loading && (
                          <button 
                            type="button" 
                            onClick={() => setQuery('')}
                            className="bg-slate-200/50 hover:bg-red-50 text-[10px] font-black text-slate-400 hover:text-red-600 px-4 py-2 rounded-xl transition-all"
                          >
                             CLEAR DRAFT
                          </button>
                       )}
                    </div>
                    
                    <button 
                      type="submit" 
                      disabled={loading || !query}
                      className="bg-slate-900 text-white font-black py-4 px-12 rounded-2xl hover:bg-teal-600 transition-all text-xs shadow-lg active:scale-95 disabled:opacity-20 flex items-center gap-3 uppercase tracking-tighter"
                    >
                      {loading ? (
                        <>
                           <span className="w-2 h-2 rounded-full bg-teal-400 animate-pulse" />
                           Deploying Swarm..
                        </>
                      ) : 'Process Thesis'}
                    </button>
                 </div>
              </div>
           </form>
        </header>
        <section className="flex-1 w-full pb-40">
           {renderCanvas()}
        </section>
      </main>
    </div>
  );
};
