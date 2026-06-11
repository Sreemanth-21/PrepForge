"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { Building2, BarChart2, Users, Map, Moon, Sun } from "lucide-react";
import { useEffect, useState } from "react";

const TargetSwordIcon = ({ className }: { className?: string }) => (
  <svg className={className} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
    <circle cx="12" cy="12" r="10" strokeOpacity="0.3" />
    <circle cx="12" cy="12" r="4" strokeOpacity="0.3" />
    <path d="M15 9L9 15" strokeWidth="2.5" />
    <path d="M9 15L7 17M15 9L17 7" strokeWidth="2" />
    <path d="M15 9L17 11M13 7L15 9" strokeWidth="1.5" />
  </svg>
);

export default function DashboardLayout({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();
  const pageName = pathname.split('/').pop()?.replace(/^\w/, c => c.toUpperCase());

  const navLinks = [
    { name: "Company", href: "/dashboard/company", icon: Building2 },
    { name: "Heatmap", href: "/dashboard/heatmap", icon: BarChart2 },
    { name: "HR", href: "/dashboard/hr", icon: Users },
    { name: "Roadmap", href: "/dashboard/roadmap", icon: Map },
  ];

  const [theme, setTheme] = useState("light");

  useEffect(() => {
    const saved = localStorage.getItem("theme");
    if (saved === "dark") {
      setTheme("dark");
    } else {
      setTheme("light");
    }
  }, []);

  const toggleTheme = () => {
    if (theme === "light") {
      setTheme("dark");
      localStorage.setItem("theme", "dark");
      document.documentElement.setAttribute("data-theme", "dark");
    } else {
      setTheme("light");
      localStorage.setItem("theme", "light");
      document.documentElement.removeAttribute("data-theme");
    }
  };

  return (
    <div className="min-h-screen bg-background text-text-primary flex flex-col transition-colors duration-200">
      {/* Navbar */}
      <nav className="sticky top-0 z-50 bg-surface/80 backdrop-blur-md border-b border-border-color">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center gap-2">
              <TargetSwordIcon className="w-6 h-6 text-accent-primary" />
              <Link href="/" className="font-heading font-bold text-xl tracking-tight hidden sm:block">
                PrepForge
              </Link>
            </div>
            <div className="flex gap-4 h-full">
              {navLinks.map((link) => {
                const Icon = link.icon;
                const isActive = pathname === link.href;
                return (
                  <Link
                    key={link.name}
                    href={link.href}
                    className={`flex items-center gap-2 px-1 border-b-2 font-medium transition-colors h-full ${
                      isActive
                        ? "border-accent-primary text-text-primary"
                        : "border-transparent text-text-muted hover:text-text-primary hover:border-text-muted/30"
                    }`}
                  >
                    <Icon className="w-4 h-4" />
                    <span className="hidden sm:inline">{link.name}</span>
                  </Link>
                );
              })}
              <div className="flex items-center ml-2 border-l border-border-color pl-4">
                <button
                  onClick={toggleTheme}
                  className="p-2 rounded-full hover:bg-surface-elevated transition-colors duration-200 text-text-muted hover:text-text-primary"
                  aria-label="Toggle theme"
                >
                  {theme === "light" ? <Moon className="w-5 h-5" /> : <Sun className="w-5 h-5" />}
                </button>
              </div>
            </div>
          </div>
        </div>
      </nav>

      {/* Main Content */}
      <main className="flex-1 max-w-7xl w-full mx-auto p-4 sm:p-6 lg:p-8">
        <div className="text-text-muted text-xs font-medium mb-6 flex items-center gap-2 uppercase tracking-wider">
          <Link href="/" className="hover:text-accent-primary transition-colors">PrepForge</Link>
          <span>/</span>
          <span>Dashboard</span>
          <span>/</span>
          <span className="text-text-primary">{pageName}</span>
        </div>
        {children}
      </main>
    </div>
  );
}
