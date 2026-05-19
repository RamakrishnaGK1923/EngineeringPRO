import DataTable from "../components/DataTable.jsx";
import GroupedBarChartCard from "../components/GroupedBarChartCard.jsx";
import MetricCard from "../components/MetricCard.jsx";
import PageHeader from "../components/PageHeader.jsx";
import { ErrorBlock, LoadingBlock } from "../components/StateBlock.jsx";
import { useApi } from "../hooks/useApi.js";

export default function Attendance() {
  const { data, loading, error } = useApi("/analytics/attendance-by-department-year");
  const allValues = data?.table?.map((row) => Number(row.avg_attendance || 0)) || [];
  const overallAverage = allValues.length ? allValues.reduce((sum, value) => sum + value, 0) / allValues.length : 0;
  const best = data?.table?.reduce((top, row) => (Number(row.avg_attendance) > Number(top?.avg_attendance || 0) ? row : top), null);

  return (
    <>
      <PageHeader title="Attendance" subtitle="Average attendance percentage of each department across admission years." />
      <div className="space-y-5 p-5 lg:p-8">
        {loading && <LoadingBlock />}
        {error && <ErrorBlock message={error} />}
        {!loading && !error && (
          <>
            <div className="grid gap-5 md:grid-cols-3">
              <MetricCard label="Years Compared" value={data.years.length} helper="Admission year cohorts" tone="teal" />
              <MetricCard label="Departments" value={data.branches.length} helper="Branches included" tone="ink" />
              <MetricCard label="Overall Average" value={`${overallAverage.toFixed(2)}%`} helper={best ? `Best: ${best.branch_code} ${best.admission_year}` : "Attendance mean"} tone="coral" />
            </div>
            <GroupedBarChartCard
              title="Department Attendance By Year"
              subtitle="Grouped by admission year, with one bar per department."
              data={data.matrix}
              series={data.branches}
            />
            <DataTable rows={data.table} />
          </>
        )}
      </div>
    </>
  );
}
