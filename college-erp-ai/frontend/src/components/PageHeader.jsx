export default function PageHeader({ title, subtitle, eyebrow = "Engineering ERP" }) {
  return (
    <header className="border-b border-line bg-white/80 px-5 py-6 backdrop-blur lg:px-8">
      <p className="text-xs font-semibold uppercase tracking-wide text-teal">{eyebrow}</p>
      <div className="mt-2 flex flex-col justify-between gap-3 md:flex-row md:items-end">
        <div>
          <h1 className="text-3xl font-semibold text-ink">{title}</h1>
          <p className="mt-2 max-w-3xl text-sm leading-6 text-slate-500">{subtitle}</p>
        </div>
        <div className="rounded border border-line bg-mist px-3 py-2 text-xs font-medium text-slate-600">
          Connected to live PostgreSQL
        </div>
      </div>
    </header>
  );
}
