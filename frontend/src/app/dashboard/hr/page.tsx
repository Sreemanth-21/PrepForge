"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { Users, AlertCircle, MessageSquare, ShieldAlert, Sparkles } from "lucide-react";

export default function HRPage() {
  const router = useRouter();
  const [data, setData] = useState<any>(null);

  useEffect(() => {
    const raw = localStorage.getItem("prepforgeData");
    if (!raw) {
      router.push("/");
      return;
    }
    const parsed = JSON.parse(raw);
    setData(parsed.hr_evaluation);
  }, [router]);

  if (data === null) {
    return (
      <div className="flex flex-col items-center justify-center p-20 glass rounded-2xl animate-in fade-in duration-500">
        <Users className="w-16 h-16 text-slate-500 mb-4 opacity-50" />
        <h2 className="text-2xl font-bold text-slate-400">No HR Data</h2>
        <p className="text-slate-500 mt-2">You didn't provide a behavioral question and answer during analysis.</p>
      </div>
    );
  }

  // Still loading state (if data is undefined but not strictly null yet)
  if (!data) return <div className="p-8 text-center animate-pulse">Loading...</div>;

  const scoreColor = 
    data.overall_score >= 8 ? "text-green-400" :
    data.overall_score >= 5 ? "text-yellow-400" : "text-red-400";

  return (
    <div className="space-y-8 animate-in fade-in slide-in-from-bottom-4 duration-500">
      <div className="flex items-center gap-3">
        <Users className="w-8 h-8 text-blue-400" />
        <h1 className="text-3xl font-bold">HR Evaluation</h1>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Overall Score */}
        <div className="glass rounded-2xl p-8 flex flex-col items-center justify-center text-center relative overflow-hidden">
          <div className="absolute inset-0 bg-gradient-to-b from-blue-500/10 to-transparent pointer-events-none"></div>
          <h3 className="text-slate-400 font-medium mb-2 uppercase tracking-widest">Overall Score</h3>
          <div className={`text-6xl font-black ${scoreColor} drop-shadow-lg`}>
            {data.overall_score}<span className="text-3xl text-slate-600">/10</span>
          </div>
        </div>

        {/* 3 Gauges */}
        <div className="lg:col-span-2 glass rounded-2xl p-6 grid grid-cols-3 gap-4 text-center">
          {[
            { label: "STAR Format", score: data.star_format },
            { label: "Completeness", score: data.completeness },
            { label: "Clarity", score: data.clarity },
          ].map((item) => (
            <div key={item.label} className="bg-slate-800/50 rounded-xl p-4 border border-slate-700/50 flex flex-col items-center justify-center">
              <span className="text-3xl font-bold text-slate-200">{item.score}</span>
              <span className="text-xs text-slate-400 mt-2 uppercase tracking-wide">{item.label}</span>
            </div>
          ))}
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Missing Components */}
        <div className="glass rounded-2xl p-6 border-t-4 border-t-red-500">
          <h2 className="text-xl font-bold mb-4 flex items-center gap-2 text-red-400">
            <ShieldAlert /> Missing Components
          </h2>
          <ul className="space-y-3">
            {data.missing_components.map((item: string, idx: number) => (
              <li key={idx} className="flex gap-3 items-start bg-red-950/20 p-3 rounded-lg text-red-200">
                <AlertCircle className="w-5 h-5 text-red-500 flex-shrink-0 mt-0.5" />
                <span>{item}</span>
              </li>
            ))}
            {data.missing_components.length === 0 && <span className="text-green-400 italic">Perfect structure!</span>}
          </ul>
        </div>

        {/* Specific Feedback */}
        <div className="glass rounded-2xl p-6 border-t-4 border-t-blue-500">
          <h2 className="text-xl font-bold mb-4 flex items-center gap-2 text-blue-400">
            <MessageSquare /> Coach Feedback
          </h2>
          <p className="text-slate-300 leading-relaxed bg-slate-800/50 p-4 rounded-xl italic border border-slate-700/50">
            "{data.specific_feedback}"
          </p>
        </div>
      </div>

      {/* Improved Answer */}
      <div className="bg-gradient-to-br from-green-900/40 to-slate-900 border border-green-500/30 rounded-2xl p-6 shadow-[0_0_30px_rgba(34,197,94,0.1)]">
        <h2 className="text-xl font-bold mb-4 flex items-center gap-2 text-green-400">
          <Sparkles /> Ideal Improved Answer
        </h2>
        <div className="prose prose-invert max-w-none text-slate-200 leading-relaxed">
          <p>{data.improved_answer_example}</p>
        </div>
      </div>
    </div>
  );
}
