import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, ReferenceLine } from 'recharts';

function ElbowChart({ elbowData }) {
    const data = elbowData.k_values.map((k, index) => ({
        k: k,
        inertia: elbowData.inertias[index],
        silhouette: elbowData.silhouette_scores[index]
    }));

    const CustomTooltip = ({ active, payload, label }) => {
        if (active && payload && payload.length) {
            return (
                <div className="bg-neutral-900 border border-neutral-700 p-3">
                    <p className="text-white text-sm font-medium">K = {label}</p>
                    {payload[0] && (
                        <p className="text-xs mt-1" style={{ color: payload[0].stroke }}>
                            {payload[0].name}: {payload[0].value.toFixed(payload[0].name === 'Silhouette' ? 4 : 2)}
                        </p>
                    )}
                </div>
            );
        }
        return null;
    };

    return (
        <div className="card">
            <div className="flex items-center justify-between mb-4">
                <p className="card-title mb-0">Cluster Selection</p>
                <div className="flex items-center gap-4 text-xs text-neutral-400">
                    <span>Optimal K: <span className="text-white">{elbowData.optimal_k}</span></span>
                    <span>Best Score: <span className="text-red-500">{elbowData.best_silhouette_score}</span></span>
                </div>
            </div>

            <div className="grid md:grid-cols-2 gap-6">
                <div>
                    <div className="mb-3">
                        <p className="text-xs text-neutral-300 font-medium">Elbow Method</p>
                        <p className="text-xs text-neutral-600 mt-1">
                            Measures within-cluster variance (inertia). The "elbow" point indicates where adding more clusters provides diminishing returns.
                        </p>
                    </div>
                    <div className="h-40">
                        <ResponsiveContainer width="100%" height="100%">
                            <LineChart data={data} margin={{ top: 5, right: 10, left: -20, bottom: 0 }}>
                                <CartesianGrid strokeDasharray="3 3" stroke="#262626" />
                                <XAxis
                                    dataKey="k"
                                    tick={{ fill: '#737373', fontSize: 10 }}
                                    axisLine={{ stroke: '#333' }}
                                    tickLine={false}
                                />
                                <YAxis
                                    tick={{ fill: '#737373', fontSize: 10 }}
                                    axisLine={{ stroke: '#333' }}
                                    tickLine={false}
                                />
                                <Tooltip content={<CustomTooltip />} />
                                <ReferenceLine x={elbowData.optimal_k} stroke="#525252" strokeDasharray="3 3" />
                                <Line
                                    name="Inertia"
                                    type="monotone"
                                    dataKey="inertia"
                                    stroke="#f59e0b"
                                    strokeWidth={1.5}
                                    dot={{ fill: '#f59e0b', r: 3 }}
                                />
                            </LineChart>
                        </ResponsiveContainer>
                    </div>
                </div>

                <div>
                    <div className="mb-3">
                        <p className="text-xs text-neutral-300 font-medium">Silhouette Score</p>
                        <p className="text-xs text-neutral-600 mt-1">
                            Measures cluster cohesion and separation. Values range from -1 to 1, higher is better. Used to select optimal K.
                        </p>
                    </div>
                    <div className="h-40">
                        <ResponsiveContainer width="100%" height="100%">
                            <LineChart data={data} margin={{ top: 5, right: 10, left: -20, bottom: 0 }}>
                                <CartesianGrid strokeDasharray="3 3" stroke="#262626" />
                                <XAxis
                                    dataKey="k"
                                    tick={{ fill: '#737373', fontSize: 10 }}
                                    axisLine={{ stroke: '#333' }}
                                    tickLine={false}
                                />
                                <YAxis
                                    tick={{ fill: '#737373', fontSize: 10 }}
                                    axisLine={{ stroke: '#333' }}
                                    tickLine={false}
                                    domain={[0, 1]}
                                />
                                <Tooltip content={<CustomTooltip />} />
                                <ReferenceLine x={elbowData.optimal_k} stroke="#525252" strokeDasharray="3 3" />
                                <Line
                                    name="Silhouette"
                                    type="monotone"
                                    dataKey="silhouette"
                                    stroke="#ef4444"
                                    strokeWidth={1.5}
                                    dot={{ fill: '#ef4444', r: 3 }}
                                />
                            </LineChart>
                        </ResponsiveContainer>
                    </div>
                </div>
            </div>
        </div>
    );
}

export default ElbowChart;
