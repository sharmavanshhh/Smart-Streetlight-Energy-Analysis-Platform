function StatsSummary({ datasetInfo, stats }) {
    return (
        <div className="mb-6">
            <div className="flex items-center justify-between mb-4">
                <h2 className="text-sm font-medium text-white">Analysis Results</h2>
                <span className="text-xs text-neutral-500">
                    {datasetInfo.optimal_clusters} clusters identified
                </span>
            </div>
        </div>
    );
}

export default StatsSummary;
