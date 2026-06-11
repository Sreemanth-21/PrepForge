"use client";
import React, { useEffect, useState, useRef } from "react";

interface AnimatedNumberProps {
  value: number;
  duration?: number; // ms
}

export default function AnimatedNumber({ value, duration = 1000 }: AnimatedNumberProps) {
  const [displayValue, setDisplayValue] = useState(0);
  const startTime = useRef<number | null>(null);

  useEffect(() => {
    let frameId: number;

    const animate = (timestamp: number) => {
      if (!startTime.current) startTime.current = timestamp;
      const progress = timestamp - startTime.current;
      
      if (progress < duration) {
        const percentage = progress / duration;
        // Ease out quad
        const easeOut = 1 - Math.pow(1 - percentage, 2);
        setDisplayValue(Math.min(value, value * easeOut));
        frameId = requestAnimationFrame(animate);
      } else {
        setDisplayValue(value);
      }
    };

    startTime.current = null;
    frameId = requestAnimationFrame(animate);

    return () => cancelAnimationFrame(frameId);
  }, [value, duration]);

  const isFloat = value % 1 !== 0;
  const formatted = isFloat ? displayValue.toFixed(1) : Math.round(displayValue);

  return <span>{formatted}</span>;
}
