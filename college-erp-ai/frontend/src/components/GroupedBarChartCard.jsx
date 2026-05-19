import { Bar, BarChart, CartesianGrid, Legend, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";

const palette = ["#147c80", "#d95f43", "#172033", "#6d5dfc", "#0f766e", "#b45309", "#be123c", "#2563eb"];

export default function GroupedBarChartCard({ title, subtitle, data, series }) {
  return (
    <section className="panel rounded p-5">
      <div className="mb-4">
        <h2 className="text-sm font-semibold text-ink">{title}</h2>
        <p className="mt-1 text-xs text-slate-500">{subtitle}</p>
      </div>
      <div className="h-[420px]">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={data} margin={{ top: 8, right: 12, left: -12, bottom: 0 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#dbe2ee" />
            <XAxis dataKey="year" tick={{ fontSize: 12, fill: "#64748b" }} tickLine={false} axisLine={false} />
            <YAxis domain={[60, 100]} tick={{ fontSize: 12, fill: "#64748b" }} tickLine={false} axisLine={false} />
            <Tooltip contentStyle={{ border: "1px solid #dbe2ee", borderRadius: 6, boxShadow: "0 12px 30px rgba(23,32,51,.12)" }} />
            <Legend wrapperStyle={{ fontSize: 12 }} />
            {series.map((name, index) => (
              <Bar key={name} dataKey={name} fill={palette[index % palette.length]} radius={[4, 4, 0, 0]} />
            ))}
          </BarChart>
        </ResponsiveContainer>
      </div>
    </section>
  );
}
