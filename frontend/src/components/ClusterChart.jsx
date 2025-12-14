import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Cell } from 'recharts';

function ClusterChart({ clusters }) {
    const data = clusters.map(cluster => ({
        name: `C${cluster.cluster_id}`,
        count: cluster.count,
        interpretation: cluster.interpretation,
        color: cluster.displayColor
    }));

    const CustomTooltip = ({ active, payload }) => {
        if (active && payload && payload.length) {
            const data = payload[0].payload;
            return (
                <div className="bg-neutral-900 border border-neutral-700 p-3">
                    <p className="text-white text-sm font-medium">{data.interpretation}</p>
                    <p className="text-neutral-400 text-xs mt-1">{data.count} streetlights</p>
                </div>
            );
        }
        return null;
    };

    return (
        <div className="card">
            <p className="card-title">Distribution by Cluster</p>
            <div className="h-64">
                <ResponsiveContainer width="100%" height="100%">
                    <BarChart data={data} margin={{ top: 10, right: 10, left: -20, bottom: 0 }}>
                        <CartesianGrid strokeDasharray="3 3" stroke="#262626" vertical={false} />
                        <XAxis
                            dataKey="name"
                            tick={{ fill: '#737373', fontSize: 11 }}
                            axisLine={{ stroke: '#333' }}
                            tickLine={false}
                        />
                        <YAxis
                            tick={{ fill: '#737373', fontSize: 11 }}
                            axisLine={{ stroke: '#333' }}
                            tickLine={false}
                        />
                        <Tooltip content={<CustomTooltip />} cursor={{ fill: 'rgba(255,255,255,0.02)' }} />
                        <Bar dataKey="count">
                            {data.map((entry, index) => (
                                <Cell key={`cell-${index}`} fill={entry.color} />
                            ))}
                        </Bar>
                    </BarChart>
                </ResponsiveContainer>
            </div>
        </div>
    );
}

export default ClusterChart;
