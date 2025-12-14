function InsightsPanel({ insights }) {
    return (
        <div className="card">
            <p className="card-title">Analysis Summary</p>

            {/* Stats Row - 4 columns */}
            <div className="grid grid-cols-4 gap-4 mb-6">
                <div className="bg-black p-4 border border-neutral-800">
                    <p className="text-2xl font-semibold text-white">{insights.statistics.total_streetlights}</p>
                    <p className="text-xs text-neutral-500 mt-1">Total Analyzed</p>
                </div>
                <div className="bg-black p-4 border border-neutral-800">
                    <p className="text-2xl font-semibold text-red-500">{insights.statistics.high_energy_percentage}%</p>
                    <p className="text-xs text-neutral-500 mt-1">High Energy ({insights.statistics.high_energy_count})</p>
                </div>
                <div className="bg-black p-4 border border-neutral-800">
                    <p className="text-2xl font-semibold text-amber-500">{insights.statistics.maintenance_percentage}%</p>
                    <p className="text-xs text-neutral-500 mt-1">Need Maintenance ({insights.statistics.maintenance_required_count})</p>
                </div>
                <div className="bg-black p-4 border border-neutral-800">
                    <p className="text-2xl font-semibold text-emerald-500">{insights.statistics.normal_percentage}%</p>
                    <p className="text-xs text-neutral-500 mt-1">Normal Operation ({insights.statistics.normal_operation_count})</p>
                </div>
            </div>

            {/* Recommendations and Alerts - side by side */}
            <div className="grid md:grid-cols-2 gap-8">
                {/* Recommendations */}
                <div>
                    <p className="text-sm font-medium text-neutral-400 mb-2">Recommendations</p>
                    <ul className="space-y-3">
                        {insights.recommendations.map((item, index) => (
                            <li key={index} className="flex items-start gap-2">
                                <span className="w-1.5 h-1.5 bg-red-500 rounded-full mt-1.5 flex-shrink-0"></span>
                                <span className="text-xs text-neutral-300 leading-relaxed text-justify">{item}</span>
                            </li>
                        ))}
                    </ul>
                </div>

                {/* Alerts */}
                <div>
                    <p className="text-sm font-medium text-neutral-400 mb-2">Alerts</p>
                    {insights.warnings.length > 0 ? (
                        <ul className="space-y-3">
                            {insights.warnings.map((item, index) => (
                                <li key={index} className="flex items-start gap-2">
                                    <span className="w-1.5 h-1.5 bg-red-500 rounded-full mt-1.5 flex-shrink-0"></span>
                                    <span className="text-xs text-neutral-300 leading-relaxed text-justify">{item}</span>
                                </li>
                            ))}
                        </ul>
                    ) : (
                        <p className="text-xs text-neutral-600">No critical alerts detected</p>
                    )}
                </div>
            </div>

            {/* Footer note */}
            <div className="mt-6 pt-4 border-t border-neutral-800">
                <p className="text-xs text-neutral-500 leading-relaxed">
                    Analysis completed using K-Means clustering with optimal cluster count determined by silhouette scoring.
                    Results are based on energy consumption patterns without prior labeling.
                </p>
            </div>
        </div>
    );
}

export default InsightsPanel;
