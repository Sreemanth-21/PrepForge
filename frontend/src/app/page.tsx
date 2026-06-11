"use client";

import { useState, useEffect } from "react";
import { useRouter } from "next/navigation";

export default function Home() {
  const router = useRouter();
  const [loading, setLoading] = useState(false);
  const [hrExpanded, setHrExpanded] = useState(false);
  const [formData, setFormData] = useState({
    company: "",
    role: "",
    experience_level: "Fresher",
    hr_question: "",
    hr_answer: "",
  });
  
  useEffect(() => {
    localStorage.removeItem("prepforgeData");
  }, []);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!formData.company || !formData.role) return;

    if (Boolean(formData.hr_question) !== Boolean(formData.hr_answer)) {
      alert("Please provide both HR Question and Answer, or leave both blank.");
      return;
    }

    setLoading(true);

    try {
      const payload: any = {
        company: formData.company,
        role: formData.role,
        experience_level: formData.experience_level,
      };
      
      if (formData.hr_question && formData.hr_answer) {
        payload.hr_question = formData.hr_question;
        payload.hr_answer = formData.hr_answer;
      }

      const apiUrl = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
      const response = await fetch(`${apiUrl}/analyze`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      if (!response.ok) {
        throw new Error(`API error: ${response.status}`);
      }

      const data = await response.json();
      localStorage.setItem("prepforgeData", JSON.stringify(data));
      router.push("/dashboard/company");
    } catch (error) {
      console.error(error);
      alert("Analysis failed. See console for details.");
      setLoading(false);
    }
  };

  return (
    <main className="min-h-screen bg-background text-text-primary flex flex-col items-center justify-center p-6 relative overflow-hidden animate-fade-in">
      {/* Decorative background gradients */}
      <div className="absolute top-[-20%] left-[-10%] w-96 h-96 bg-accent-primary rounded-full blur-[120px] opacity-20 pointer-events-none"></div>
      <div className="absolute bottom-[-20%] right-[-10%] w-96 h-96 bg-blue-600 rounded-full blur-[120px] opacity-20 pointer-events-none"></div>

      {/* Hero Section */}
      <div className="z-10 text-center mb-12 max-w-3xl">
        <h1 className="text-5xl md:text-6xl font-heading font-extrabold mb-4 tracking-tight">
          Know exactly what they'll ask.
        </h1>
        <p className="text-xl text-text-muted">
          Company-specific interview intelligence. Not guesses.
        </p>
      </div>

      <div className="z-10 w-full max-w-2xl bg-surface-elevated rounded-2xl p-8 shadow-2xl transition-all duration-300 border border-surface">
        {loading ? (
          <div className="flex flex-col items-center justify-center py-20 space-y-6">
            <div className="w-16 h-16 rounded-full border-4 border-surface border-t-accent-primary animate-spin"></div>
            <h2 className="text-2xl font-heading font-bold animate-pulse text-text-primary">Assembling PrepForge...</h2>
            <p className="text-text-muted">Running 5 intelligent agents. This may take 15-30 seconds.</p>
          </div>
        ) : (
          <form onSubmit={handleSubmit} className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div className="space-y-2">
                <label className="text-sm font-semibold text-text-muted uppercase tracking-wider">Company Name</label>
                <input
                  required
                  type="text"
                  placeholder="e.g. Google, Amazon"
                  className="w-full bg-surface border border-surface-elevated rounded-lg px-4 py-3 text-text-primary placeholder-text-muted/50 focus:outline-none focus:ring-2 focus:ring-accent-primary transition-all"
                  value={formData.company}
                  onChange={(e) => setFormData({ ...formData, company: e.target.value })}
                />
              </div>
              <div className="space-y-2">
                <label className="text-sm font-semibold text-text-muted uppercase tracking-wider">Role</label>
                <input
                  required
                  type="text"
                  placeholder="e.g. SDE Intern"
                  className="w-full bg-surface border border-surface-elevated rounded-lg px-4 py-3 text-text-primary placeholder-text-muted/50 focus:outline-none focus:ring-2 focus:ring-accent-primary transition-all"
                  value={formData.role}
                  onChange={(e) => setFormData({ ...formData, role: e.target.value })}
                />
              </div>
            </div>

            <div className="space-y-2">
              <label className="text-sm font-semibold text-text-muted uppercase tracking-wider">Experience Level</label>
              <select
                className="w-full bg-surface border border-surface-elevated rounded-lg px-4 py-3 text-text-primary focus:outline-none focus:ring-2 focus:ring-accent-primary transition-all"
                value={formData.experience_level}
                onChange={(e) => setFormData({ ...formData, experience_level: e.target.value })}
              >
                <option value="Fresher">Fresher</option>
                <option value="1-2 years">1-2 years</option>
                <option value="3+ years">3+ years</option>
              </select>
            </div>

            <div className="pt-6 mt-6 border-t border-surface">
              <button 
                type="button"
                onClick={() => setHrExpanded(!hrExpanded)}
                className="flex items-center text-text-muted hover:text-accent-primary transition-colors font-semibold"
              >
                {hrExpanded ? '− Hide HR Practice' : '+ Practice HR Answer (optional)'}
              </button>
              
              <div className={`space-y-5 overflow-hidden transition-all duration-500 ease-in-out ${hrExpanded ? 'max-h-[500px] opacity-100 mt-4' : 'max-h-0 opacity-0 mt-0'}`}>
                <div className="space-y-2">
                  <label className="text-sm font-semibold text-text-muted uppercase tracking-wider">Behavioral Question</label>
                  <textarea
                    rows={2}
                    placeholder="e.g. Tell me about a time you worked in a team."
                    className="w-full bg-surface border border-surface-elevated rounded-lg px-4 py-3 text-text-primary placeholder-text-muted/50 focus:outline-none focus:ring-2 focus:ring-accent-primary transition-all resize-none"
                    value={formData.hr_question}
                    onChange={(e) => setFormData({ ...formData, hr_question: e.target.value })}
                  />
                </div>
                <div className="space-y-2">
                  <label className="text-sm font-semibold text-text-muted uppercase tracking-wider">Your Answer</label>
                  <textarea
                    rows={4}
                    placeholder="Type your answer here..."
                    className="w-full bg-surface border border-surface-elevated rounded-lg px-4 py-3 text-text-primary placeholder-text-muted/50 focus:outline-none focus:ring-2 focus:ring-accent-primary transition-all resize-none"
                    value={formData.hr_answer}
                    onChange={(e) => setFormData({ ...formData, hr_answer: e.target.value })}
                  />
                </div>
              </div>
            </div>

            <button
              type="submit"
              className="w-full bg-gradient-to-r from-accent-primary to-blue-500 text-white font-bold font-heading text-lg py-4 rounded-xl shadow-lg hover:shadow-[0_0_20px_rgba(108,99,255,0.4)] transition-all duration-300 transform hover:scale-[1.02]"
            >
              Analyze & Generate Roadmap
            </button>
            <div className="text-text-muted text-sm text-center tracking-widest uppercase font-semibold mt-8 pt-4 border-t border-surface-elevated/50">
              15+ Companies &nbsp;·&nbsp; 5 AI Agents &nbsp;·&nbsp; 7-Day Roadmaps &nbsp;·&nbsp; STAR Scoring
            </div>
          </form>
        )}
      </div>
    </main>
  );
}
