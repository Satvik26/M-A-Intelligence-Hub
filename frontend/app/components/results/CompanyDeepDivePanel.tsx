"use client";

import React, { useEffect } from "react";
import type { CompanyResult } from "../../lib/types/agent";

interface CompanyDeepDivePanelProps {
  company: CompanyResult | null;
  unitLabel: string;
  onClose: () => void;
}

export const CompanyDeepDivePanel: React.FC<CompanyDeepDivePanelProps> = ({
  company,
  unitLabel,
  onClose,
}) => {
  useEffect(() => {
    if (!company) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") onClose();
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [company, onClose]);

  if (!company) return null;

  return (
    <>
      <button
        type="button"
        aria-label="Close detail panel"
        className="fixed inset-0 z-[60] bg-slate-900/40 backdrop-blur-[2px] animate-in fade-in duration-200"
        onClick={onClose}
      />
      <aside
        role="dialog"
        aria-labelledby="deep-dive-title"
        className="fixed right-0 top-0 z-[70] h-full w-full max-w-md border-l border-slate-200 bg-white shadow-2xl shadow-slate-900/15 flex flex-col animate-in slide-in-from-right duration-300"
      >
        <div className="flex items-start justify-between gap-4 border-b border-slate-100 p-6">
          <div>
            <p className="text-[10px] font-bold uppercase tracking-widest text-teal-600">
              Deep dive · {unitLabel}
            </p>
            <h2
              id="deep-dive-title"
              className="mt-1 text-2xl font-extrabold text-slate-900 tracking-tight"
            >
              {company.name}
            </h2>
            <p className="mt-2 text-sm text-slate-500">
              Fit score{" "}
              <span className="font-bold text-slate-800">{company.score}%</span>
            </p>
          </div>
          <button
            type="button"
            onClick={onClose}
            className="rounded-lg p-2 text-slate-400 hover:bg-slate-100 hover:text-slate-700 transition-colors"
          >
            <span className="sr-only">Close</span>
            <svg className="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>

        <div className="flex-1 overflow-y-auto p-6 flex flex-col gap-8">
          <div className="grid grid-cols-2 gap-3">
            {[
              ["Revenue est.", company.revenue || "N/A"],
              ["Growth", company.growth || "N/A"],
              ["EBITDA multiple", company.multiple != null ? `${company.multiple}x` : "N/A"],
              ["Headcount", String(company.headcount ?? 0)],
              ["EBITDA", company.ebitda || "N/A"],
            ].map(([k, v]) => (
              <div key={k} className="rounded-xl border border-slate-100 bg-slate-50/80 p-3">
                <div className="text-[9px] font-bold uppercase tracking-wider text-slate-400">{k}</div>
                <div className="mt-1 text-sm font-semibold text-slate-900">{v}</div>
              </div>
            ))}
          </div>

          <div>
            <h3 className="text-[10px] font-bold uppercase tracking-widest text-slate-400 mb-2">
              Investment rationale
            </h3>
            <p className="text-sm leading-relaxed text-slate-700 whitespace-pre-wrap">
              {company.rationale}
            </p>
          </div>

          <div className="rounded-xl border border-dashed border-teal-200 bg-teal-50/50 p-4 text-xs text-teal-900">
            Export to deal room, comparables, and IC memo are not wired to the API yet—this
            panel is your full live view of the screening result.
          </div>
        </div>
      </aside>
    </>
  );
};
