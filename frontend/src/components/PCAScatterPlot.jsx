import { ScatterChart, Scatter, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, ZAxis } from 'recharts';

function PCAScatterPlot({ pcaData, clusters }) {
    const scatterData = {};

    pcaData.data.forEach((point, index) => {
        const clusterId = pcaData.labels[index];
        if (!scatterData[clusterId]) {
            scatterData[clusterId] = [];
        }
        scatterData[clusterId].push({
            x: point[0],
            y: point[1],
            cluster: clusterId
        });
    });

    const CustomTooltip = ({ active, payload }) => {
        if (active && payload && payload.length) {
            const point = payload[0].payload;
            const cluster = clusters.find(c => c.cluster_id === point.cluster);
            return (
                <div className="bg-neutral-900 border border-neutral-700 p-3">
                    <p className="text-white text-sm font-medium">Cluster {point.cluster}</p>
                    <p className="text-neutral-400 text-xs">{cluster?.interpretation}</p>
                </div>
            );
        }
        return null;
    };

    return (
        <div className="card">
            <div className="flex items-center justify-between mb-4">
                <p className="card-title mb-0">PCA Projection</p>
                <span className="text-xs text-neutral-600">
                    {pcaData.total_variance_explained}% variance
                </span>
            </div>

            <div className="h-64">
                <ResponsiveContainer width="100%" height="100%">
                    <ScatterChart margin={{ top: 10, right: 10, left: -20, bottom: 0 }}>
                        <CartesianGrid strokeDasharray="3 3" stroke="#262626" />
                        <XAxis
                            type="number"
                            dataKey="x"
                            tick={{ fill: '#737373', fontSize: 11 }}
                            axisLine={{ stroke: '#333' }}
                            tickLine={false}
                        />
                        <YAxis
                            type="number"
                            dataKey="y"
                            tick={{ fill: '#737373', fontSize: 11 }}
                            axisLine={{ stroke: '#333' }}
                            tickLine={false}
                        />
                        <ZAxis range={[30, 30]} />
                        <Tooltip content={<CustomTooltip />} />

                        {Object.entries(scatterData).map(([clusterId, points]) => {
                            const cluster = clusters.find(c => c.cluster_id === parseInt(clusterId));
                            return (
                                <Scatter
                                    key={clusterId}
                                    data={points}
                                    fill={cluster?.displayColor || '#525252'}
                                    opacity={0.8}
                                />
                            );
                        })}
                    </ScatterChart>
                </ResponsiveContainer>
            </div>
        </div>
    );
}

export default PCAScatterPlot;
