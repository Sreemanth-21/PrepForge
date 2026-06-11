"use client";
import React, { useEffect, useState } from "react";
import AnimatedNumber from "./AnimatedNumber";

interface ArcGaugeProps {
  score: number; // 0 to 100
  label?: string;
}

export default function ArcGauge({ score, label }: ArcGaugeProps) {
  const [mounted, setMounted] = useState(false);
  
  useEffect(() => {
    setMounted(true);
  }, []);

  const normalizedScore = Math.max(0, Math.min(100, score));
  
  const size = 200;
  const strokeWidth = 16;
  const radius = (size - strokeWidth) / 2;
  const center = size / 2;
  
  // Full semicircle from 180deg to 0deg (left to right)
  const startAngle = 180;
  const endAngle = 0;
  
  const polarToCartesian = (cx: number, cy: number, r: number, angleDeg: number) => {
    const rad = (angleDeg * Math.PI) / 180;
    return { x: cx + r * Math.cos(rad), y: cy - r * Math.sin(rad) };
  };
  
  const start = polarToCartesian(center, center, radius, startAngle);
  const end = polarToCartesian(center, center, radius, endAngle);
  
  const trackPath = `M ${start.x} ${start.y} A ${radius} ${radius} 0 0 1 ${end.x} ${end.y}`;
  
  // Score arc — sweep only score/100 * 180 degrees from the left (startAngle)
  const scoreAngle = 180 - (normalizedScore / 100) * 180;
  const scoreEnd = polarToCartesian(center, center, radius, scoreAngle);
  
  // If score is 0, just render a tiny dot or nothing to avoid NaN/weird paths
  const scorePath = normalizedScore > 0 
    ? `M ${start.x} ${start.y} A ${radius} ${radius} 0 0 1 ${scoreEnd.x} ${scoreEnd.y}`
    : `M ${start.x} ${start.y}`;
  
  const color = normalizedScore < 40 ? '#ff4d6d' : normalizedScore < 70 ? '#ffaa00' : '#00d68f';

  return (
    <div className="relative flex flex-col items-center justify-center w-full max-w-[200px] mx-auto">
      <svg
        viewBox={`0 0 ${size} ${size/2 + strokeWidth/2}`}
        width="100%"
        preserveAspectRatio="xMidYMid meet"
        className="w-full h-auto overflow-visible"
        style={{ filter: "drop-shadow(0 4px 6px rgba(0,0,0,0.3))" }}
      >
        {/* Background Track */}
        <path
          d={trackPath}
          fill="none"
          stroke="#1a1a2e"
          strokeWidth={strokeWidth}
          strokeLinecap="round"
        />
        {/* Foreground Score */}
        {mounted && normalizedScore > 0 && (
          <path
            d={scorePath}
            fill="none"
            stroke={color}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            style={{ 
              transition: "stroke-dashoffset 1.5s ease-out, stroke 0.3s ease",
              strokeDasharray: Math.PI * radius,
              strokeDashoffset: 0,
              animation: "dash 1.5s ease-out forwards"
            }}
          />
        )}
      </svg>
      <style dangerouslySetInnerHTML={{__html: `
        @keyframes dash {
          from { stroke-dashoffset: ${Math.PI * radius}; }
          to { stroke-dashoffset: 0; }
        }
      `}} />
      <div className="absolute bottom-0 flex flex-col items-center translate-y-2">
        <span className="text-4xl font-heading font-bold text-text-primary" style={{ color }}>
          {mounted ? <AnimatedNumber value={score} duration={1500} /> : 0}
        </span>
        {label && <span className="text-xs text-text-muted mt-1 uppercase tracking-wider font-semibold">{label}</span>}
      </div>
    </div>
  );
}
