"use client";

import Icon from "./Icon";

export default function TuanTuan({
  name = "tt-bust",
  size = 46,
  className,
}: {
  name?: string;
  size?: number;
  className?: string;
}) {
  return <Icon name={name} size={size} className={className} />;
}
