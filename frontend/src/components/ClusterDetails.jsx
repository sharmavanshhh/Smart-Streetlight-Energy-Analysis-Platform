function ClusterDetails({ clusters }) {
    return (
        <div className="card">
            <p className="card-title">Cluster Details</p>

            <div className="overflow-x-auto">
                <table className="w-full text-sm">
                    <thead>
                        <tr className="text-left text-neutral-500 border-b border-neutral-800">
                            <th className="py-3 px-3 font-medium text-xs">Cluster</th>
                            <th className="py-3 px-3 font-medium text-xs">Type</th>
                            <th className="py-3 px-3 font-medium text-xs">Count</th>
                            <th className="py-3 px-3 font-medium text-xs">Energy</th>
                            <th className="py-3 px-3 font-medium text-xs">Hours</th>
                            <th className="py-3 px-3 font-medium text-xs">Intensity</th>
                            <th className="py-3 px-3 font-medium text-xs">Faults</th>
                            <th className="py-3 px-3 font-medium text-xs">Priority</th>
                        </tr>
                    </thead>
                    <tbody>
                        {clusters.map(cluster => (
                            <tr
                                key={cluster.cluster_id}
                                className="border-b border-neutral-800/50 hover:bg-neutral-800/30"
                            >
                                <td className="py-3 px-3">
                                    <span className="text-white font-medium">{cluster.cluster_id}</span>
                                </td>
                                <td className="py-3 px-3 text-neutral-300">{cluster.interpretation}</td>
                                <td className="py-3 px-3 text-white">
                                    {cluster.count}
                                    <span className="text-neutral-600 ml-1 text-xs">({cluster.percentage}%)</span>
                                </td>
                                <td className="py-3 px-3 text-neutral-400">{cluster.avg_energy} kWh</td>
                                <td className="py-3 px-3 text-neutral-400">{cluster.avg_hours}h</td>
                                <td className="py-3 px-3 text-neutral-400">{cluster.avg_intensity}%</td>
                                <td className="py-3 px-3 text-neutral-400">{cluster.avg_faults}</td>
                                <td className="py-3 px-3">
                                    <span className={`
                    text-xs font-medium
                    ${cluster.priority === 'High'
                                            ? 'text-red-500'
                                            : cluster.priority === 'Medium'
                                                ? 'text-amber-500'
                                                : 'text-emerald-500'}
                  `}>
                                        {cluster.priority}
                                    </span>
                                </td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </div>
    );
}

export default ClusterDetails;
