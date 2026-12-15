import React, { useEffect, useState } from 'react';
import { Download } from 'lucide-react';

interface NavbarProps {
  activeTab: string;
  setActiveTab: (tab: string) => void;
  onOpenExportModal: () => void;
}

export const Navbar: React.FC<NavbarProps> = ({
  activeTab,
  setActiveTab,
  onOpenExportModal,
}) => {
  const [lang, setLang] = useState<'en' | 'pt'>(() => {
    const saved =
      typeof window !== 'undefined' ? window.localStorage.getItem('ceo_lang') : null;
    return saved === 'pt' ? 'pt' : 'en';
  });

  useEffect(() => {
    try {
      window.localStorage.setItem('ceo_lang', lang);
    } catch {
      // ignora caso o navegador bloqueie o localStorage
    }
  }, [lang]);

  const labels = {
    en: {
      executiveSummary: 'Executive Summary',
      revenueTracker: 'Revenue Tracker',
      decisionMatrix: 'Decision Matrix',
      comparison: 'Path A vs Path B',
      agentCouncil: 'Agent Council',
      actionPlan: '7-Day Action Plan',
      costs: 'Treasury ($0 Spend)',
      exportBriefing: 'Export CEO Briefing',
    },
    pt: {
      executiveSummary: 'Resumo Executivo',
      revenueTracker: 'Receitas',
      decisionMatrix: 'Matriz de Decisão',
      comparison: 'Caminho A vs B',
      agentCouncil: 'Conselho de Agentes',
      actionPlan: 'Plano de 7 Dias',
      costs: 'Tesouraria ($0 Gasto)',
      exportBriefing: 'Exportar Briefing CEO',
    },
  }[lang];

  return (
    <header className="sticky top-0 z-40 bg-slate-900 border-b border-slate-800 px-6 py-3.5">
      <div className="max-w-7xl mx-auto flex items-center justify-between gap-6">
        {/* Zone 1: Single text element wordmark */}
        <button
          onClick={() => setActiveTab('executive_summary')}
          className="text-base font-bold tracking-tight text-white hover:text-indigo-400 transition-colors whitespace-nowrap shrink-0 text-left cursor-pointer"
        >
          Autonomous Business CEO
        </button>

        {/* Zone 2: Navigation links */}
        <nav className="hidden md:flex items-center gap-6 text-xs font-medium text-slate-300">
          <button
            onClick={() => setActiveTab('executive_summary')}
            className={`transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
              activeTab === 'executive_summary'
                ? 'text-white border-b-2 border-indigo-500 pb-1 font-semibold'
                : 'hover:text-white'
            }`}
          >
            {labels.executiveSummary}
          </button>

          <button
            onClick={() => setActiveTab('revenue_tracker')}
            className={`transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
              activeTab === 'revenue_tracker'
                ? 'text-white border-b-2 border-emerald-500 pb-1 font-semibold'
                : 'hover:text-white'
            }`}
          >
            {labels.revenueTracker}
          </button>

          <button
            onClick={() => setActiveTab('decision_matrix')}
            className={`transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
              activeTab === 'decision_matrix'
                ? 'text-white border-b-2 border-indigo-500 pb-1 font-semibold'
                : 'hover:text-white'
            }`}
          >
            {labels.decisionMatrix}
          </button>

          <button
            onClick={() => setActiveTab('comparison')}
            className={`transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
              activeTab === 'comparison'
                ? 'text-white border-b-2 border-indigo-500 pb-1 font-semibold'
                : 'hover:text-white'
            }`}
          >
            {labels.comparison}
          </button>

          <button
            onClick={() => setActiveTab('agent_council')}
            className={`transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
              activeTab === 'agent_council'
                ? 'text-white border-b-2 border-indigo-500 pb-1 font-semibold'
                : 'hover:text-white'
            }`}
          >
            {labels.agentCouncil}
          </button>

          <button
            onClick={() => setActiveTab('action_plan')}
            className={`transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
              activeTab === 'action_plan'
                ? 'text-white border-b-2 border-indigo-500 pb-1 font-semibold'
                : 'hover:text-white'
            }`}
          >
            {labels.actionPlan}
          </button>

          <button
            onClick={() => setActiveTab('costs')}
            className={`transition-colors whitespace-nowrap shrink-0 cursor-pointer ${
              activeTab === 'costs'
                ? 'text-white border-b-2 border-indigo-500 pb-1 font-semibold'
                : 'hover:text-white'
            }`}
          >
            {labels.costs}
          </button>
        </nav>

        {/* Zone 3: Language switcher + primary action */}
        <div className="flex items-center gap-3 shrink-0">
          <div className="flex items-center bg-slate-800 rounded-md p-0.5 border border-slate-700 text-xs font-semibold">
            <button
              type="button"
              onClick={() => setLang('en')}
              className={`px-2 py-1 rounded transition-colors cursor-pointer ${
                lang === 'en' ? 'bg-indigo-500 text-white' : 'text-slate-300 hover:text-white'
              }`}
            >
              EN
            </button>
            <button
              type="button"
              onClick={() => setLang('pt')}
              className={`px-2 py-1 rounded transition-colors cursor-pointer ${
                lang === 'pt' ? 'bg-indigo-500 text-white' : 'text-slate-300 hover:text-white'
              }`}
            >
              PT
            </button>
          </div>

          <button
            onClick={onOpenExportModal}
            className="flex items-center gap-1.5 px-3.5 py-1.5 text-xs font-semibold text-slate-900 bg-emerald-400 hover:bg-emerald-300 rounded-md transition-colors whitespace-nowrap shrink-0 cursor-pointer"
          >
            <Download className="w-3.5 h-3.5" />
            {labels.exportBriefing}
          </button>
        </div>
      </div>
    </header>
  );
};
