// frontend/app/page.tsx
"use client";

import { useEffect, useState } from "react";

type MarketBase = {
  id: string;
  provider: string;
  provider_id: string;
  title: string;
  url?: string;
  current_price: number;
  trend?: string;
  trend_score?: number;
  last_updated: string;
};

export default function HomePage() {
  const [markets, setMarkets] = useState<MarketBase[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch("http://localhost:8000/markets")
      .then((res) => res.json())
      .then((data) => setMarkets(data))
      .catch((err) => {
        console.error(err);
        setMarkets([]);
      })
      .finally(() => setLoading(false));
  }, []);

  return (
    <main className="min-h-screen bg-slate-950 text-slate-100 flex justify-center">
      <div className="w-full max-w-4xl py-12 px-4">
        <h1 className="text-3xl font-bold mb-6">
          Prediction Market Analyzer
        </h1>
        {loading ? (
          <p className="text-slate-400">Loading markets...</p>
        ) : markets.length === 0 ? (
          <p className="text-slate-400">No markets found.</p>
        ) : (
          <div className="space-y-3">
            {markets.map((m) => (
              <a key={m.id}
                href={`#`} // later: route to /markets/[id]
                className="block rounded-lg border border-slate-800 bg-slate-900/60 px-4 py-3 hover:border-sky-500/70 hover:bg-slate-900 transition"
              >
                <div className="flex items-center justify-between gap-4">
                  <div>
                    <p className="font-medium">{m.title}</p>
                    <p className="text-xs text-slate-500">
                      {m.provider} •{" "}
                      {new Date(m.last_updated).toLocaleString()}
                    </p>
                  </div>
                  <div className="text-right">
                    <p className="text-lg font-semibold">
                      {(m.current_price * 100).toFixed(1)}%
                    </p>
                    {m.trend && (
                      <p className={`text-xs ${
                        m.trend === "up"
                          ? "text-emerald-400"
                          : m.trend === "down"
                          ? "text-red-400"
                          : "text-slate-400"
                      }`}
                      >
                        trend: {m.trend}
                      </p>
                    )}
                  </div>
                </div>
              </a>
            ))}
          </div>
        )}
      </div>
    </main>
  );
}

