import ChartCard from "../components/ChartCard.jsx";
import MetricCard from "../components/MetricCard.jsx";
import PageHeader from "../components/PageHeader.jsx";
import { ErrorBlock, LoadingBlock } from "../components/StateBlock.jsx";
import { useApi } from "../hooks/useApi.js";

export default function Dashboard() {
  const students = useApi("/analytics/branch-wise-students");
  const placements = useApi("/analytics/placement-stats");
  const packages = useApi("/analytics/highest-package");

  const loading = students.loading || placements.loading || packages.loading;
  const error = students.error || placements.error || packages.error;
  const totalStudents = students.data?.values?.reduce((sum, value) => sum + Number(value || 0), 0) || 0;
  const totalPlacements = placements.data?.values?.reduce((sum, value) => sum + Number(value || 0), 0) || 0;
  const highestPackage = Math.max(...(packages.data?.values || [0]));

  return (
    <>
      <PageHeader title="Dashboard" subtitle="A live operations view for academic strength, placements, and branch performance." />
      <div className="space-y-5 p-5 lg:p-8">
        {loading && <LoadingBlock />}
        {error && <ErrorBlock message={error} />}
        {!loading && !error && (
          <>
            <div className="grid gap-5 md:grid-cols-3">
              <MetricCard label="Total Students" value={totalStudents.toLocaleString()} helper="Across all active branches" tone="teal" />
              <MetricCard label="Placement Offers" value={totalPlacements.toLocaleString()} helper="Branch-wise placement records" tone="coral" />
              <MetricCard label="Top Package" value={`${highestPackage.toFixed(2)} LPA`} helper="Highest package tracked" tone="ink" />
            </div>
            <div className="grid gap-5 xl:grid-cols-3">
              <ChartCard title="Branch Wise Students" data={students.data} color="#147c80" />
              <ChartCard title="Placement Stats" data={placements.data} color="#d95f43" />
              <ChartCard title="Highest Package" data={packages.data} color="#172033" />
            </div>
          </>
        )}
      </div>
    </>
  );
}
