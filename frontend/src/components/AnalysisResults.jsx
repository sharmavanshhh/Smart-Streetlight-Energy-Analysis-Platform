import StatsSummary from './StatsSummary';
import ClusterChart from './ClusterChart';
import PCAScatterPlot from './PCAScatterPlot';
import ElbowChart from './ElbowChart';
import ClusterDetails from './ClusterDetails';
import InsightsPanel from './InsightsPanel';

// Consistent color palette for clusters - unique colors that don't repeat
const CLUSTER_COLORS = [
    '#ef4444', // red
    '#3b82f6', // blue
    '#22c55e', // green
    '#f59e0b', // amber
    '#8b5cf6', // violet
    '#ec4899', // pink
    '#06b6d4', // cyan
    '#84cc16', // lime
    '#f97316', // orange
    '#6366f1', // indigo
];

function AnalysisResults({ results }) {
    // Assign consistent colors to clusters
    const clustersWithColors = results.clusters.map((cluster, index) => ({
        ...cluster,
        displayColor: CLUSTER_COLORS[index % CLUSTER_COLORS.length]
    }));

    return (
        <div className="mt-8 space-y-6">
            <StatsSummary
                datasetInfo={results.dataset_info}
                stats={results.insights.statistics}
            />

            <div className="grid lg:grid-cols-2 gap-6">
                <PCAScatterPlot
                    pcaData={results.pca_results}
                    clusters={clustersWithColors}
                />
                <ClusterChart clusters={clustersWithColors} />
            </div>

            <ElbowChart elbowData={results.elbow_analysis} />

            <ClusterDetails clusters={clustersWithColors} />

            <InsightsPanel insights={results.insights} />
        </div>
    );
}

export default AnalysisResults;
