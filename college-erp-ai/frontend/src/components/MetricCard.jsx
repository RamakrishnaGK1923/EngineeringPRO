export default function MetricCard({ label, value, helper, tone = "teal" }) {
  const toneClass = {
    teal: "bg-teal text-white",
    coral: "bg-coral text-white",
    ink: "bg-ink text-white"
  }[tone];

  return (
    <section className="panel rounded p-5">
      <div className={`mb-4 h-1.5 w-12 rounded ${toneClass}`} />
      <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">{label}</p>
      <p className="mt-2 text-3xl font-semibold text-ink">{value}</p>
      <p className="mt-2 text-sm text-slate-500">{helper}</p>
    </section>
  );
}
