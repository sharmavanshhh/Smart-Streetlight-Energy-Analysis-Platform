function WelcomePanel() {
    return (
        <div className="mt-8">
            {/* Hero Section with Image */}
            <div className="relative overflow-hidden mb-8">
                <img
                    src="https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=1200&h=400&fit=crop"
                    alt="City streetlights at night"
                    className="w-full h-48 object-cover opacity-40"
                />
                <div className="absolute inset-0 bg-gradient-to-r from-black via-black/80 to-transparent"></div>
                <div className="absolute inset-0 flex items-center p-8">
                    <div>
                        <h2 className="text-xl font-semibold text-white mb-2">
                            Smart City Energy Analysis
                        </h2>
                        <p className="text-neutral-400 max-w-xl text-sm">
                            Upload streetlight consumption data to discover hidden patterns using
                            unsupervised machine learning. No labels required.
                        </p>
                    </div>
                </div>
            </div>

            {/* Process Steps */}
            <div className="grid sm:grid-cols-4 gap-4 mb-8">
                {[
                    { step: '01', title: 'Upload', desc: 'CSV dataset' },
                    { step: '02', title: 'Process', desc: 'K-Means + PCA' },
                    { step: '03', title: 'Cluster', desc: 'Pattern discovery' },
                    { step: '04', title: 'Insight', desc: 'Recommendations' },
                ].map((item, i) => (
                    <div key={i} className="stat-card">
                        <span className="text-2xl font-light text-red-500">{item.step}</span>
                        <p className="text-white font-medium mt-2">{item.title}</p>
                        <p className="text-xs text-neutral-500">{item.desc}</p>
                    </div>
                ))}
            </div>

            {/* ML Info Grid */}
            <div className="grid md:grid-cols-3 gap-4">
                <div className="card">
                    <h4 className="text-white font-medium mb-2">K-Means Clustering</h4>
                    <p className="text-xs text-neutral-400 leading-relaxed">
                        Groups streetlights based on consumption similarity.
                        Distance-based algorithm that finds natural groupings in the data.
                    </p>
                </div>
                <div className="card">
                    <h4 className="text-white font-medium mb-2">PCA Reduction</h4>
                    <p className="text-xs text-neutral-400 leading-relaxed">
                        Reduces 4 features to 2 dimensions for visualization
                        while preserving maximum data variance.
                    </p>
                </div>
                <div className="card">
                    <h4 className="text-white font-medium mb-2">Auto Interpretation</h4>
                    <p className="text-xs text-neutral-400 leading-relaxed">
                        Clusters are labeled automatically based on statistical
                        properties — no manual classification needed.
                    </p>
                </div>
            </div>
        </div>
    );
}

export default WelcomePanel;
