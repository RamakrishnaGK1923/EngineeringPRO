import DataTable from "../components/DataTable.jsx";
import MetricCard from "../components/MetricCard.jsx";
import PageHeader from "../components/PageHeader.jsx";
import { ErrorBlock, LoadingBlock } from "../components/StateBlock.jsx";
import { useApi } from "../hooks/useApi.js";

export default function Students() {
  const { data, loading, error } = useApi("/students");

  return (
    <>
      <PageHeader title="Students" subtitle="Browse student profiles with academic year, branch, attendance, CGPA, and backlog details." />
      <div className="space-y-5 p-5 lg:p-8">
        {loading && <LoadingBlock />}
        {error && <ErrorBlock message={error} />}
        {!loading && !error && (
          <>
            <div className="grid gap-5 md:grid-cols-3">
              <MetricCard label="Loaded Records" value={data.length.toLocaleString()} helper="Student profiles available" tone="teal" />
              <MetricCard label="Visible Rows" value={Math.min(data.length, 100)} helper="Optimized table preview" tone="ink" />
              <MetricCard label="Data Source" value="Live" helper="PostgreSQL college_erp schema" tone="coral" />
            </div>
            <DataTable rows={data} />
          </>
        )}
      </div>
    </>
  );
}
