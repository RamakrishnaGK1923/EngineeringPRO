export default function DataTable({ rows }) {
  const visibleRows = rows?.slice(0, 100) || [];
  const columns = visibleRows.length ? Object.keys(visibleRows[0]).slice(0, 8) : [];

  if (!visibleRows.length) {
    return <div className="soft-panel rounded p-6 text-sm text-slate-500">No records found.</div>;
  }

  return (
    <div className="panel overflow-hidden rounded">
      {rows.length > visibleRows.length && (
        <div className="border-b border-line bg-mist px-4 py-2 text-xs font-medium text-slate-500">
          Showing first {visibleRows.length} of {rows.length} records.
        </div>
      )}
      <div className="overflow-x-auto">
        <table className="min-w-full divide-y divide-line text-sm">
          <thead className="bg-slate-50">
            <tr>
              {columns.map((column) => (
                <th key={column} className="px-4 py-3 text-left text-xs font-bold uppercase tracking-wide text-slate-500">
                  {column.replaceAll("_", " ")}
                </th>
              ))}
            </tr>
          </thead>
          <tbody className="divide-y divide-line">
            {visibleRows.map((row, index) => (
              <tr key={row.id ?? index} className="transition hover:bg-mist">
                {columns.map((column) => (
                  <td key={column} className="max-w-64 truncate px-4 py-3 text-slate-700">
                    {row[column] == null ? "-" : String(row[column])}
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
