import DataTable from "../components/DataTable.jsx";
import MetricCard from "../components/MetricCard.jsx";
import PageHeader from "../components/PageHeader.jsx";
import { ErrorBlock, LoadingBlock } from "../components/StateBlock.jsx";
import { useApi } from "../hooks/useApi.js";

export default function Professors() {
  const { data, loading, error } = useApi("/professors");

  return (
    <>
      <PageHeader title="Professors" subtitle="Faculty directory with branch, designation, experience, and contact details." />
      <div className="space-y-5 p-5 lg:p-8">
        {loading && <LoadingBlock />}
        {error && <ErrorBlock message={error} />}
        {!loading && !error && (
          <>
            <div className="grid gap-5 md:grid-cols-3">
              <MetricCard label="Faculty Records" value={data.length.toLocaleString()} helper="Professors loaded" tone="teal" />
              <MetricCard label="Directory View" value="100" helper="Rows rendered at a time" tone="ink" />
              <MetricCard label="Branch Mapping" value="On" helper="Joined with branch details" tone="coral" />
            </div>
            <DataTable rows={data} />
          </>
        )}
      </div>
    </>
  );
}
