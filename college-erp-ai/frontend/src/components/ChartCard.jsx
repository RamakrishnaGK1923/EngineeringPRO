import { Bar, BarChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";

export default function ChartCard({ title, data, color = "#147c80" }) {
  const chartData = (data?.labels || []).map((label, index) => ({ label, value: data.values?.[index] ?? 0 }));
  const total = chartData.reduce((sum, item) => sum + Number(item.value || 0), 0);

  return (
    <section className="panel rounded p-5">
      <div className="mb-4 flex items-start justify-between gap-4">
        <div>
          <h2 className="text-sm font-semibold text-ink">{title}</h2>
          <p className="mt-1 text-xs text-slate-500">{chartData.length} groups tracked</p>
        </div>
        <div className="rounded bg-mist px-3 py-1 text-xs font-semibold text-slate-600">
          {Number.isInteger(total) ? total.toLocaleString() : total.toFixed(2)}
        </div>
      </div>
      <div className="h-72">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart data={chartData} margin={{ top: 8, right: 10, left: -16, bottom: 0 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#dbe2ee" />
            <XAxis dataKey="label" tick={{ fontSize: 11, fill: "#64748b" }} tickLine={false} axisLine={false} />
            <YAxis tick={{ fontSize: 11, fill: "#64748b" }} tickLine={false} axisLine={false} />
            <Tooltip contentStyle={{ border: "1px solid #dbe2ee", borderRadius: 6, boxShadow: "0 12px 30px rgba(23,32,51,.12)" }} />
            <Bar dataKey="value" fill={color} radius={[5, 5, 0, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </div>
    </section>
  );
}
