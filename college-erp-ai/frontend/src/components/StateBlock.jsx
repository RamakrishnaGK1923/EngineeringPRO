export function LoadingBlock() {
  return (
    <div className="panel rounded p-6 text-sm text-slate-500">
      <div className="h-3 w-40 animate-pulse rounded bg-slate-200" />
      <div className="mt-3 h-3 w-64 animate-pulse rounded bg-slate-100" />
    </div>
  );
}

export function ErrorBlock({ message }) {
  return <div className="rounded border border-red-200 bg-red-50 p-5 text-sm font-medium text-red-700">{message || "Unable to load data."}</div>;
}
