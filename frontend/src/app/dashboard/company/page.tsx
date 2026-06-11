"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { CheckCircle2, AlertTriangle } from "lucide-react";

export default function CompanyPage() {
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
    if (!parsed.company_analysis) {
      setError(true);
    } else {
      setData(parsed.company_analysis);
    }
  }, [router]);

  if (error) return <div className="p-8 text-center text-accent-danger font-heading font-bold">Analysis failed to generate for this section. Please try again or check backend logs.</div>;
  if (!data) return <div className="p-8 text-center animate-pulse text-text-muted">Loading...</div>;

  const difficultyColor = 
    data.difficulty_level === "Easy" ? "text-accent-success border-accent-success/50" :
    data.difficulty_level === "Hard" ? "text-accent-danger border-accent-danger/50" :
    "text-accent-warning border-accent-warning/50";

  const getTechStyle = (tech: string) => {
    const t = tech.toLowerCase();
    if (['python', 'java', 'c++', 'c#', 'javascript', 'go', 'c', 'apex'].includes(t)) return "border-purple-500/50 text-purple-300 bg-purple-500/10";
    if (['sql', 'mysql', 'postgresql', 'mongodb', 'dynamodb', 'redis', 'cassandra', 'sql server'].includes(t)) return "border-blue-500/50 text-blue-300 bg-blue-500/10";
    if (['aws', 'azure', 'gcp', 'kubernetes', 'kafka', 'spark', 'cloud'].includes(t)) return "border-orange-500/50 text-orange-300 bg-orange-500/10";
    return "border-surface-elevated text-text-primary bg-surface-elevated";
  };

  return (
    <div className="space-y-12 animate-fade-in">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-6 border-b border-surface-elevated pb-8">
        <div>
          <h1 className="text-4xl font-heading font-bold mb-2">Company Profile</h1>
          <blockquote className="border-l-4 border-accent-primary/40 pl-4 italic text-text-muted text-lg mt-4">
            {data.culture_notes}
          </blockquote>
        </div>
        <div className={`flex items-center px-5 py-2 rounded-full border bg-surface font-heading font-bold shadow-sm ${difficultyColor}`}>
          <span className="w-2 h-2 rounded-full bg-current animate-pulse mr-2" />
          {data.difficulty_level} Difficulty
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* Interview Rounds */}
        <div className="lg:col-span-2 bg-surface-elevated rounded-2xl p-8 transition-transform hover:-translate-y-1 hover:shadow-lg duration-200">
          <h2 className="text-2xl font-heading font-bold mb-8">Interview Process</h2>
          
          <div className="relative flex flex-col sm:flex-row items-start sm:items-start justify-between w-full gap-8 sm:gap-0 overflow-x-auto pb-4 pt-2">
            <div className="absolute top-[20px] left-10 right-10 h-[2px] bg-accent-primary/30 hidden sm:block z-0"></div>
            {data.interview_rounds.map((round: string, idx: number) => (
              <div key={idx} className="relative flex flex-col items-center shrink-0 w-32 z-10">
                <span className="w-10 h-10 rounded-full bg-surface-elevated text-accent-primary flex items-center justify-center font-bold font-heading border-2 border-accent-primary/50 ring-4 ring-surface-elevated shadow-sm">
                  {idx + 1}
                </span>
                <div className="mt-4 font-medium text-text-primary text-sm text-center whitespace-normal leading-tight px-2">
                  {round}
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Tech Stack */}
        <div className="bg-surface-elevated rounded-2xl p-8 transition-transform hover:-translate-y-1 hover:shadow-lg duration-200">
          <h2 className="text-2xl font-heading font-bold mb-6">Technology Stack</h2>
          <div className="flex flex-wrap gap-3">
            {data.tech_stack.map((tech: string, idx: number) => (
              <span key={idx} className={`px-4 py-2 border rounded-xl text-sm font-medium shadow-sm transition-colors ${getTechStyle(tech)}`}>
                {tech}
              </span>
            ))}
          </div>
        </div>

        {/* Tips */}
        <div className="bg-surface-elevated rounded-2xl p-8 transition-transform hover:-translate-y-1 hover:shadow-lg duration-200">
          <h2 className="text-2xl font-heading font-bold mb-6 text-accent-success">Preparation Tips</h2>
          <ul className="space-y-4">
            {data.tips.map((tip: string, idx: number) => (
              <li key={idx} className="flex gap-4 items-start bg-background p-4 rounded-xl border border-surface">
                <CheckCircle2 className="w-6 h-6 text-accent-success shrink-0" />
                <span className="text-text-primary leading-relaxed">{tip}</span>
              </li>
            ))}
          </ul>
        </div>

        {/* Common Mistakes */}
        <div className="lg:col-span-2 bg-surface-elevated rounded-2xl p-8 transition-transform hover:-translate-y-1 hover:shadow-lg duration-200">
          <h2 className="text-2xl font-heading font-bold mb-6 text-accent-danger">Common Mistakes</h2>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            {data.common_mistakes.map((mistake: string, idx: number) => (
              <div key={idx} className="flex gap-4 items-start bg-accent-danger/10 p-5 rounded-xl border border-accent-danger/20">
                <AlertTriangle className="w-6 h-6 text-accent-danger shrink-0" />
                <span className="text-accent-danger/90 font-medium leading-relaxed">{mistake}</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
