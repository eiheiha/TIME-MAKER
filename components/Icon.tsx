"use client";

import React from "react";

function viewBoxOf(name: string): string {
  if (name === "tt-bust") return "0 0 120 108";
  if (name === "logo-mark") return "0 0 64 64";
  if (name.startsWith("tt-")) return "0 0 200 214";
  return "0 0 24 24";
}

export interface IconProps {
  name: string; // symbol id, e.g. "ic-home", "tt-hello"
  className?: string;
  size?: number;
  stroke?: string;
  fill?: string;
  strokeWidth?: number;
  style?: React.CSSProperties;
  onClick?: React.MouseEventHandler<SVGSVGElement>;
}

export default function Icon({ name, className, size, stroke, fill, strokeWidth, style, onClick }: IconProps) {
  const isLineIcon = name.startsWith("ic-");
  const vb = viewBoxOf(name);
  const mergedStyle: React.CSSProperties = {
    stroke: isLineIcon ? stroke ?? "currentColor" : "none",
    fill: isLineIcon ? fill ?? "none" : "none",
    strokeWidth: strokeWidth ?? 1.8,
    strokeLinecap: "round" as const,
    strokeLinejoin: "round" as const,
    flex: "none",
    ...(size ? { width: size, height: size } : {}),
    ...(onClick ? { cursor: "pointer" } : {}),
    ...style,
  };
  return (
    <svg viewBox={vb} className={className} style={mergedStyle} aria-hidden onClick={onClick}>
      <use href={`#${name}`} />
    </svg>
  );
}
