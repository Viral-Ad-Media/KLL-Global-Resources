'use client';

import { useEffect, useState } from 'react';

// Renders the year the site was built, then switches to the visitor's current
// year in the browser, so the footer never goes stale between deploys.
export default function CurrentYear() {
  const [year, setYear] = useState(() => new Date().getFullYear());
  useEffect(() => {
    setYear(new Date().getFullYear());
  }, []);
  return <>{year}</>;
}
