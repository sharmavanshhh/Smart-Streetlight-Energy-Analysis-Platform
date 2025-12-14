import { useState, useRef } from 'react';

function FileUpload({ onAnalyze, isLoading, hasResults, onReset }) {
    const [selectedFile, setSelectedFile] = useState(null);
    const [dragActive, setDragActive] = useState(false);
    const [validationResult, setValidationResult] = useState(null);
    const [validating, setValidating] = useState(false);
    const fileInputRef = useRef(null);

    const requiredColumns = [
        'Streetlight_ID',
        'Avg_Energy_kWh',
        'Daily_Usage_Hours',
        'Light_Intensity',
        'Fault_Count'
    ];

    const validateCSV = async (file) => {
        setValidating(true);
        try {
            const text = await file.text();
            const lines = text.trim().split('\n');
            if (lines.length < 2) {
                setValidationResult({ valid: false, error: 'File is empty or has no data rows' });
                return;
            }

            const headers = lines[0].split(',').map(h => h.trim().replace(/"/g, ''));

            const missing = requiredColumns.filter(col => !headers.includes(col));
            const extra = headers.filter(col => !requiredColumns.includes(col));

            if (missing.length > 0) {
                setValidationResult({
                    valid: false,
                    error: `Missing columns: ${missing.join(', ')}`,
                    headers,
                    missing,
                    extra
                });
            } else {
                setValidationResult({
                    valid: true,
                    headers,
                    extra,
                    rowCount: lines.length - 1
                });
            }
        } catch (err) {
            setValidationResult({ valid: false, error: 'Could not read file' });
        }
        setValidating(false);
    };

    const handleDrag = (e) => {
        e.preventDefault();
        e.stopPropagation();
        if (e.type === 'dragenter' || e.type === 'dragover') {
            setDragActive(true);
        } else if (e.type === 'dragleave') {
            setDragActive(false);
        }
    };

    const handleDrop = (e) => {
        e.preventDefault();
        e.stopPropagation();
        setDragActive(false);

        if (e.dataTransfer.files && e.dataTransfer.files[0]) {
            const file = e.dataTransfer.files[0];
            if (file.name.endsWith('.csv')) {
                setSelectedFile(file);
                validateCSV(file);
            }
        }
    };

    const handleFileSelect = (e) => {
        if (e.target.files && e.target.files[0]) {
            setSelectedFile(e.target.files[0]);
            validateCSV(e.target.files[0]);
        }
    };

    const handleSubmit = () => {
        if (selectedFile && validationResult?.valid) {
            onAnalyze(selectedFile);
        }
    };

    const handleReset = () => {
        setSelectedFile(null);
        setValidationResult(null);
        if (fileInputRef.current) {
            fileInputRef.current.value = '';
        }
        onReset();
    };

    // Determine button states
    const canAnalyze = selectedFile && validationResult?.valid && !isLoading && !hasResults;
    const canReset = selectedFile || hasResults;

    return (
        <div className="card">
            <div className="flex items-center justify-between mb-5">
                <div></div>
            </div>

            <div className="grid md:grid-cols-2 gap-6">
                {/* Drop Zone */}
                <div
                    onDragEnter={handleDrag}
                    onDragLeave={handleDrag}
                    onDragOver={handleDrag}
                    onDrop={handleDrop}
                    onClick={() => !selectedFile && fileInputRef.current?.click()}
                    className={`
            relative border border-dashed p-8 transition-all duration-150 min-h-[160px]
            flex flex-col items-center justify-center
            ${selectedFile ? 'cursor-default' : 'cursor-pointer'}
            ${dragActive
                            ? 'border-red-500 bg-red-500/5'
                            : 'border-neutral-700 hover:border-neutral-600'}
          `}
                >
                    <input
                        ref={fileInputRef}
                        type="file"
                        accept=".csv"
                        onChange={handleFileSelect}
                        className="hidden"
                    />

                    {selectedFile ? (
                        <div className="text-center">
                            <svg className="w-8 h-8 mx-auto text-neutral-400 mb-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                <path strokeLinecap="square" strokeLinejoin="miter" strokeWidth={1.5} d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                            </svg>
                            <p className="text-white font-medium">{selectedFile.name}</p>
                            <p className="mt-1 text-xs text-neutral-500">
                                {(selectedFile.size / 1024).toFixed(1)} KB
                                {validationResult?.rowCount && ` • ${validationResult.rowCount} rows`}
                            </p>
                        </div>
                    ) : (
                        <div className="text-center">
                            <svg className="w-8 h-8 mx-auto text-neutral-600 mb-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                <path strokeLinecap="square" strokeLinejoin="miter" strokeWidth={1.5} d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-8l-4-4m0 0L8 8m4-4v12" />
                            </svg>
                            <p className="text-neutral-300">Drop CSV file here</p>
                            <p className="mt-1 text-xs text-neutral-600">or click to browse</p>
                        </div>
                    )}
                </div>

                {/* Columns Validation */}
                <div className="flex flex-col justify-between">
                    <div>
                        <p className="text-xs text-neutral-500 mb-3">
                            {selectedFile ? 'Column Validation:' : 'Required Columns:'}
                        </p>
                        <div className="bg-black py-3 px-1 space-y-1.5 border border-neutral-800">
                            {requiredColumns.map((col, i) => {
                                const isPresent = validationResult?.headers?.includes(col);
                                const isMissing = validationResult?.missing?.includes(col);

                                return (
                                    <div key={i} className="flex items-center gap-2 text-xs">
                                        {selectedFile && validationResult ? (
                                            isPresent ? (
                                                <svg className="w-4 h-4 text-emerald-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                                    <path strokeLinecap="square" strokeWidth={2} d="M5 13l4 4L19 7" />
                                                </svg>
                                            ) : (
                                                <svg className="w-4 h-4 text-red-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                                    <path strokeLinecap="square" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                                                </svg>
                                            )
                                        ) : (
                                            <span className="w-4 h-4 flex items-center justify-center text-neutral-600">•</span>
                                        )}
                                        <span className={`${isMissing ? 'text-red-500' : isPresent ? 'text-emerald-500' : 'text-neutral-500'}`}>
                                            {col}
                                        </span>
                                    </div>
                                );
                            })}
                        </div>

                        {/* Extra Columns Warning */}
                        {validationResult?.extra?.length > 0 && (
                            <p className="mt-2 text-xs text-neutral-500">
                                Extra columns will be ignored: {validationResult.extra.join(', ')}
                            </p>
                        )}
                    </div>

                    {/* Two buttons side by side */}
                    <div className="mt-4 flex gap-3">
                        <button
                            onClick={handleSubmit}
                            disabled={!canAnalyze}
                            className="flex-1 bg-red-600 hover:bg-red-700 text-white font-medium py-2 px-4 transition-colors duration-150 disabled:opacity-40 disabled:cursor-not-allowed"
                        >
                            {isLoading ? 'Processing...' : validating ? 'Validating...' : 'Analyze'}
                        </button>
                        <button
                            onClick={handleReset}
                            disabled={!canReset}
                            className="flex-1 bg-neutral-700/50 hover:bg-neutral-800 text-white font-medium py-2 px-4 transition-colors duration-150 disabled:opacity-40 disabled:cursor-not-allowed"
                        >
                            Reset
                        </button>
                    </div>
                </div>
            </div>
        </div>
    );
}

export default FileUpload;
