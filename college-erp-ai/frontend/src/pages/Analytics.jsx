import ChartCard from "../components/ChartCard.jsx";
import PageHeader from "../components/PageHeader.jsx";
import { ErrorBlock, LoadingBlock } from "../components/StateBlock.jsx";
import { useApi } from "../hooks/useApi.js";

const charts = [
  ["Branch Wise Students", "/analytics/branch-wise-students", "#147c80"],
  ["Placement Stats", "/analytics/placement-stats", "#d95f43"],
  ["Backlog Analysis", "/analytics/backlog-analysis", "#172033"],
  ["CGPA Distribution", "/analytics/cgpa-distribution", "#6d5dfc"],
  ["Attendance Analysis", "/analytics/attendance-analysis", "#0f766e"],
  ["Year Wise Performance", "/analytics/year-wise-performance", "#b45309"]
];

export default function Analytics() {
  const branchStudents = useApi("/analytics/branch-wise-students");
  const placementStats = useApi("/analytics/placement-stats");
  const backlogAnalysis = useApi("/analytics/backlog-analysis");
  const cgpaDistribution = useApi("/analytics/cgpa-distribution");
  const attendanceAnalysis = useApi("/analytics/attendance-analysis");
  const yearWisePerformance = useApi("/analytics/year-wise-performance");
  const apiResponses = [branchStudents, placementStats, backlogAnalysis, cgpaDistribution, attendanceAnalysis, yearWisePerformance];
  const responses = charts.map(([title, path, color], index) => ({ title, path, color, ...apiResponses[index] }));
  const loading = responses.some((item) => item.loading);
  const error = responses.find((item) => item.error)?.error;

  return (
    <>
      <PageHeader title="Analytics" subtitle="Chart-ready academic, placement, backlog, CGPA, attendance, and yearly performance APIs." />
      <div className="space-y-5 p-5 lg:p-8">
        {loading && <LoadingBlock />}
        {error && <ErrorBlock message={error} />}
        {!loading && !error && (
          <div className="grid gap-5 xl:grid-cols-2">
            {responses.map((item) => (
              <ChartCard key={item.title} title={item.title} data={item.data} color={item.color} />
            ))}
          </div>
        )}
      </div>
    </>
  );
}
