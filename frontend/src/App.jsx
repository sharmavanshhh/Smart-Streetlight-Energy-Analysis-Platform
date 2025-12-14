import { useState } from 'react';
import Header from './components/Header';
import FileUpload from './components/FileUpload';
import AnalysisResults from './components/AnalysisResults';
import WelcomePanel from './components/WelcomePanel';

function App() {
    const [analysisResults, setAnalysisResults] = useState(null);
    const [isLoading, setIsLoading] = useState(false);
    const [error, setError] = useState(null);

    const handleAnalyze = async (file) => {
        setIsLoading(true);
        setError(null);
        setAnalysisResults(null);

        try {
            const formData = new FormData();
            formData.append('file', file);

            const response = await fetch('/api/analyze', {
                method: 'POST',
                body: formData,
            });

            const data = await response.json();

            if (!response.ok || !data.success) {
                throw new Error(data.error || 'Analysis failed');
            }

            setAnalysisResults(data);
        } catch (err) {
            setError(err.message || 'An error occurred during analysis');
        } finally {
            setIsLoading(false);
        }
    };

    const handleReset = () => {
        setAnalysisResults(null);
        setError(null);
    };

    return (
        <div className="min-h-screen bg-black">
            <Header />

            <main className="max-w-8xl mx-auto px-16 lg:px-32 py-8">
                <FileUpload
                    onAnalyze={handleAnalyze}
                    isLoading={isLoading}
                    hasResults={analysisResults !== null}
                    onReset={handleReset}
                />

                {error && (
                    <div className="mt-6 bg-red-900/20 border border-red-800/50 p-4">
                        <p className="text-red-400 text-sm">{error}</p>
                    </div>
                )}

                {isLoading && (
                    <div className="mt-12 flex flex-col items-center justify-center py-16">
                        <div className="w-8 h-8 border-2 border-red-500 border-t-transparent rounded-full animate-spin"></div>
                        <p className="mt-4 text-neutral-400 text-sm">Running analysis...</p>
                    </div>
                )}

                {!isLoading && !analysisResults && !error && (
                    <WelcomePanel />
                )}

                {!isLoading && analysisResults && (
                    <AnalysisResults results={analysisResults} />
                )}
            </main>

            <footer className="border-t border-neutral-900 mt-12">
                <div className="max-w-7xl mx-auto px-6 lg:px-8 py-4">
                    <p className="text-center text-xs text-neutral-600">
                        Smart Streetlight Energy Analysis Platform
                    </p>
                </div>
            </footer>
        </div>
    );
}

export default App;
