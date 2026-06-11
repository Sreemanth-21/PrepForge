"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { BrainCircuit } from "lucide-react";
import ArcGauge from "@/components/ArcGauge";

export default function RoadmapPage() {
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
    if (!parsed.preparation_roadmap) {
      setError(true);
    } else {
      setData(parsed.preparation_roadmap);
    }
  }, [router]);

  if (error) return <div className="p-8 text-center text-accent-danger font-heading font-bold">Analysis failed to generate for this section. Please try again or check backend logs.</div>;
  if (!data) return <div className="p-8 text-center animate-pulse text-text-muted">Loading...</div>;

  return (
    <div className="space-y-12 animate-fade-in">
      <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-8 border-b border-surface-elevated pb-8">
        <div>
          <h1 className="text-4xl font-heading font-bold mb-2">7-Day Battle Plan</h1>
          <p className="text-text-muted">Your structured, step-by-step roadmap to interview success.</p>
        </div>

        {/* Readiness Score Arc Gauge */}
        <div className="w-48 shrink-0">
          <ArcGauge score={data.readiness_score} label="Overall Readiness" />
        </div>
      </div>

      {/* 7 Day Roadmap Timeline */}
      <div className="relative pl-4 md:pl-10 space-y-8">
        {/* Main Vertical Line spanning the whole container */}
        <div className="absolute left-[27px] md:left-[70px] top-4 bottom-4 w-[2px] bg-surface-elevated hidden sm:block"></div>
        
        {data.seven_day_roadmap.map((dayData: any) => {
          const isMock = dayData.day === 7;
          const isHR = dayData.day === 6;
          
          return (
            <div key={dayData.day} className="relative flex flex-col sm:flex-row gap-6 items-start">
              {/* Timeline Dot & Label */}
              <div className="relative z-10 flex sm:flex-col items-center justify-start gap-4 sm:gap-2 sm:w-20 shrink-0 bg-background py-2">
                <div className="absolute left-1/2 -translate-x-1/2 w-[2px] h-full bg-surface-elevated -z-10 hidden sm:block"></div>
                <div className={`w-4 h-4 rounded-full ${isMock ? 'bg-accent-warning shadow-[0_0_10px_rgba(255,170,0,0.8)]' : isHR ? 'bg-[#ffaa00] shadow-[0_0_10px_rgba(255,170,0,0.5)]' : 'bg-accent-primary'} ring-4 ring-background z-10`}></div>
                <span className={`text-sm font-bold font-heading bg-background z-10 py-1 ${isMock ? 'text-accent-warning' : isHR ? 'text-[#ffaa00]' : 'text-text-muted'}`}>
                  DAY {dayData.day}
                </span>
              </div>

              {/* Day Card */}
              <div 
                className={`flex-1 p-6 md:p-8 rounded-2xl transition-transform hover:-translate-y-1 hover:shadow-lg duration-200 border-l-4 ${
                  isMock ? "border-l-[#00d68f] border-y border-r border-y-surface border-r-surface shadow-[0_0_20px_rgba(0,214,143,0.1)] bg-surface-elevated" : 
                  isHR ? "border-l-[#ffaa00] bg-surface-elevated" :
                  "border-l-accent-primary bg-surface-elevated"
                }`}
              >
                <h3 className={`text-2xl font-heading font-bold mb-6 ${isMock ? 'text-accent-warning' : 'text-text-primary'}`}>
                  {dayData.focus}
                </h3>

                <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
                  <div>
                    <h4 className="text-xs font-semibold text-text-muted uppercase tracking-wider mb-3">
                      Tasks
                    </h4>
                    <ul className="space-y-2">
                      {dayData.tasks.map((t: string, i: number) => (
                        <li key={i} className="text-sm text-text-primary flex items-start gap-2">
                          <span className="text-accent-primary mt-0.5 opacity-70">•</span> {t}
                        </li>
                      ))}
                    </ul>
                  </div>

                  <div className="space-y-6">
                    <div>
                      <h4 className="text-xs font-semibold text-text-muted uppercase tracking-wider mb-3">
                        Resources
                      </h4>
                      <div className="flex flex-wrap gap-2">
                        {dayData.resources.map((r: string, i: number) => (
                          <a 
                            key={i} 
                            href={`https://www.google.com/search?q=${encodeURIComponent(r)}`} 
                            target="_blank" 
                            rel="noopener noreferrer"
                            className="text-xs px-3 py-1 bg-background text-text-muted hover:text-accent-primary hover:border-accent-primary/50 transition-colors rounded-full border border-surface-elevated/50 flex items-center gap-1 group"
                          >
                            {r}
                            <span className="opacity-0 group-hover:opacity-100 transition-opacity">↗</span>
                          </a>
                        ))}
                      </div>
                    </div>
                    
                    <div>
                      <h4 className="text-xs font-semibold text-text-muted uppercase tracking-wider mb-2">
                        Success Metric
                      </h4>
                      <p className="text-sm italic text-text-primary border-l-2 border-accent-primary/50 pl-3">
                        {dayData.success_metric}
                      </p>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          );
        })}
      </div>

      {/* Prediction Card */}
      <div className="mt-12 bg-surface-elevated rounded-2xl p-6 lg:p-8 flex flex-col md:flex-row gap-8 items-center transition-transform hover:-translate-y-1 hover:shadow-lg duration-200">
        <div className="flex-shrink-0 p-5 bg-background rounded-full">
          <BrainCircuit className="w-8 h-8 text-accent-primary" />
        </div>
        <div className="flex-1">
          <h2 className="text-2xl font-heading font-bold mb-3">AI Interview Prediction</h2>
          <p className="text-text-primary text-lg">
            Based on current metrics, you are most likely to struggle in the <strong className="text-accent-danger font-heading">{data.interview_prediction.most_likely_round_to_struggle}</strong>.
          </p>
          <p className="text-sm text-text-muted mt-3">
            Reason: {data.interview_prediction.reason}
          </p>
        </div>
        <div className="flex-shrink-0 text-center px-8 py-4 bg-background rounded-2xl border border-surface-elevated flex flex-col items-center justify-center min-w-[120px]">
          <div className="text-xs text-text-muted uppercase tracking-widest mb-2">Confidence</div>
          <div className="text-3xl mb-1">
            {data.interview_prediction.confidence === 'High' ? '🎯' : data.interview_prediction.confidence === 'Medium' ? '⚠️' : '💡'}
          </div>
          <div className={`text-xl font-heading font-bold ${data.interview_prediction.confidence === 'High' ? 'text-accent-success' : data.interview_prediction.confidence === 'Medium' ? 'text-accent-warning' : 'text-text-primary'}`}>
            {data.interview_prediction.confidence}
          </div>
        </div>
      </div>
    </div>
  );
}
