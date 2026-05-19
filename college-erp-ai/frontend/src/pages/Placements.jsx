import DataTable from "../components/DataTable.jsx";
import MetricCard from "../components/MetricCard.jsx";
import PageHeader from "../components/PageHeader.jsx";
import { ErrorBlock, LoadingBlock } from "../components/StateBlock.jsx";
import { useApi } from "../hooks/useApi.js";

export default function Placements() {
  const { data, loading, error } = useApi("/placements");

  return (
    <>
      <PageHeader title="Placements" subtitle="Company offers, roles, packages, offer types, and joining timelines." />
      <div className="space-y-5 p-5 lg:p-8">
        {loading && <LoadingBlock />}
        {error && <ErrorBlock message={error} />}
        {!loading && !error && (
          <>
            <div className="grid gap-5 md:grid-cols-3">
              <MetricCard label="Placement Records" value={data.length.toLocaleString()} helper="Offers and interview outcomes" tone="teal" />
              <MetricCard label="Highest Package" value={`${Math.max(...data.map((item) => Number(item.package_lpa || 0))).toFixed(2)} LPA`} helper="Top visible package value" tone="coral" />
              <MetricCard label="Table Preview" value="100" helper="Rows rendered for speed" tone="ink" />
            </div>
            <DataTable rows={data} />
          </>
        )}
      </div>
    </>
  );
}
