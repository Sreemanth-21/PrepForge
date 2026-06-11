"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import AnimatedNumber from "@/components/AnimatedNumber";

export default function HeatmapPage() {
  const router = useRouter();
  const [data, setData] = useState<any>(null);
  const [error, setError] = useState(false);

  useEffect(() => {
    const raw = localStorage.getItem("prepforgeData");
    if (!raw) {
      router.push("/");
      return;
    }
    const parsed = JSON.parse(raw);
    if (!parsed.technical_analysis) {
      setError(true);
    } else {
      setData(parsed.technical_analysis);
    }
  }, [router]);

  if (error) return <div className="p-8 text-center text-accent-danger font-heading font-bold">Analysis failed to generate for this section. Please try again or check backend logs.</div>;
  if (!data) return <div className="p-8 text-center animate-pulse text-text-muted">Loading...</div>;

  const getHeatmapStyle = (score: number) => {
    if (score > 60) return "bg-gradient-to-r from-accent-primary to-accent-success shadow-[0_0_15px_rgba(108,99,255,0.5)]";
    if (score >= 30) return "bg-gradient-to-r from-accent-warning to-accent-primary";
    return "bg-gradient-to-r from-accent-danger to-accent-warning";
  };

  return (
    <div className="space-y-12 animate-fade-in">
      <div>
        <h1 className="text-4xl font-heading font-bold mb-2">Technical Heatmap</h1>
        <p className="text-text-muted">Analysis of topic frequency and difficulty distributions.</p>
        <p className="text-text-muted text-sm mt-1">Based on 15+ recent interview experiences</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-12">
        {/* Heatmap Progress Bars */}
        <div className="lg:col-span-2 py-4">
          <h2 className="text-2xl font-heading font-bold mb-8">Topic Frequency Analysis</h2>
          <div className="space-y-6">
            {Object.entries(data.topic_heatmap)
              .sort(([, a], [, b]) => (b as number) - (a as number))
              .map(([topic, score]) => (
                <div key={topic} className="space-y-2">
                  <div className="flex justify-between text-sm font-medium">
                    <span className="text-text-primary text-base">{topic}</span>
                  </div>
                  <div className="h-10 w-full bg-surface-elevated rounded-lg overflow-hidden">
                    <div 
                      className={`h-full rounded-lg flex items-center justify-end pr-3 transition-all duration-1000 ${getHeatmapStyle(score as number)}`}
                      style={{ width: `${score}%` }}
                    >
                      <span className="text-xs font-bold text-white drop-shadow-md">
                        <AnimatedNumber value={score as number} />%
                      </span>
                    </div>
                  </div>
                </div>
            ))}
          </div>
        </div>

        {/* Priority & Weak Areas */}
        <div className="space-y-10 py-4">
          <div>
            <h2 className="text-2xl font-heading font-bold mb-6">Weak Areas</h2>
            <div className="flex flex-wrap gap-3">
              {data.weak_areas.map((area: string, idx: number) => {
                const score = data.topic_heatmap[area] || 0;
                const sizeClass = score <= 10 ? 'text-xs' : score <= 30 ? 'text-sm' : 'text-base';
                return (
                  <span key={idx} className={`px-4 py-1.5 bg-accent-danger text-white rounded-full font-medium shadow-sm ${sizeClass}`}>
                    {area}
                  </span>
                );
              })}
              {data.weak_areas.length === 0 && <span className="text-text-muted italic">None detected!</span>}
            </div>
          </div>

          <div>
            <h2 className="text-2xl font-heading font-bold mb-6">Prep Priority</h2>
            <ol className="space-y-3 list-decimal list-inside text-text-primary">
              {data.prep_priority.slice(0, 5).map((topic: string, idx: number) => (
                <li key={idx} className="pb-2 border-b border-surface-elevated last:border-0">{topic}</li>
              ))}
            </ol>
          </div>
        </div>
      </div>

      {/* Top 10 Questions */}
      <div className="py-4 border-t border-surface-elevated pt-12">
        <h2 className="text-2xl font-heading font-bold mb-8">Top 10 Likely Questions</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {data.likely_questions.map((q: string, idx: number) => (
            <div key={idx} className="flex gap-4 p-6 bg-surface-elevated rounded-xl transition-transform hover:-translate-y-1 hover:shadow-lg duration-200">
              <span className="font-heading font-bold text-accent-primary opacity-50 text-2xl">{String(idx + 1).padStart(2, '0')}</span>
              <p className="text-text-primary leading-relaxed">{q}</p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
