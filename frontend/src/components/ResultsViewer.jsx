import React, { useState } from 'react';

export default function ResultsViewer({ result, onReset, token }) {
    const [showHeatmap, setShowHeatmap] = useState(false);

    if (!result) return null;

    // Paths
    const baseUrl = "http://localhost:8000";
    const originalImage = `${baseUrl}/${result.file_path}`;
    const heatmapImage = result.heatmap_path ? `${baseUrl}/${result.heatmap_path}` : null;

    const handleDownloadReport = async () => {
        try {
            const response = await fetch(`${baseUrl}/report/${result.id}`, {
                headers: {
                    'Authorization': `Bearer ${token}`
                }
            });
            const blob = await response.blob();
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `KidneySense.pdf`;
            document.body.appendChild(a);
            a.click();
            a.remove();
        } catch (err) {
            console.error("Download failed", err);
            alert("Failed to download report");
        }
    };

    return (
        <div className="animate-fade-in">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem' }}>
                <h2>Analysis Results</h2>
                <div style={{ display: 'flex', gap: '1rem' }}>
                    <button className="glass-button" onClick={handleDownloadReport} style={{ background: 'var(--success)' }}>
                        Download PDF Report
                    </button>
                    <button className="glass-button" onClick={onReset} style={{ background: 'var(--surface-light)', boxShadow: 'none' }}>
                        New Analysis
                    </button>
                </div>
            </div>

            <div className="grid-layout">
                {/* Image & Visualization */}
                <div className="glass-panel" style={{ padding: '1rem' }}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
                        <h3>Scan Visualization</h3>
                        <div style={{ display: 'flex', gap: '0.5rem' }}>
                            <button
                                onClick={() => setShowHeatmap(false)}
                                style={{
                                    padding: '0.2rem 0.6rem',
                                    borderRadius: '1rem',
                                    border: 'none',
                                    background: !showHeatmap ? 'var(--primary)' : 'var(--surface-light)',
                                    color: 'white',
                                    cursor: 'pointer'
                                }}
                            >
                                Segmentation
                            </button>
                            <button
                                onClick={() => setShowHeatmap(true)}
                                style={{
                                    padding: '0.2rem 0.6rem',
                                    borderRadius: '1rem',
                                    border: 'none',
                                    background: showHeatmap ? 'var(--primary)' : 'var(--surface-light)',
                                    color: 'white',
                                    cursor: 'pointer'
                                }}
                            >
                                Heatmap
                            </button>
                        </div>
                    </div>

                    <div style={{ position: 'relative', borderRadius: '0.5rem', overflow: 'hidden', minHeight: '300px', background: '#000', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                        <img
                            src={showHeatmap && heatmapImage ? heatmapImage : originalImage}
                            alt="Scan"
                            style={{ maxWidth: '100%', maxHeight: '400px', display: 'block' }}
                        />
                        {!showHeatmap && result.stone_present && result.segmentation && (
                            <div
                                style={{
                                    position: 'absolute',
                                    top: `${result.segmentation.y}%`,
                                    left: `${result.segmentation.x}%`,
                                    width: `${result.segmentation.width}%`,
                                    height: `${result.segmentation.height}%`,
                                    border: '3px solid var(--error)',
                                    backgroundColor: 'rgba(239, 68, 68, 0.2)',
                                    boxShadow: '0 0 15px var(--error)',
                                    animation: 'pulse 2s infinite'
                                }}
                            ></div>
                        )}
                    </div>
                </div>

                {/* Details */}
                <div className="glass-panel" style={{ padding: '2rem' }}>
                    <h3 style={{ marginBottom: '1.5rem' }}>Diagnostic Report</h3>

                    {/* Diagnosis - Always show this prominently */}
                    <div style={{ background: 'rgba(99, 102, 241, 0.15)', padding: '1.5rem', borderRadius: '0.75rem', marginBottom: '2rem', border: '2px solid var(--primary)' }}>
                        <p style={{ color: 'var(--text-muted)', fontSize: '0.9rem', marginBottom: '0.5rem' }}>Diagnosis</p>
                        <p style={{ fontSize: '1.8rem', fontWeight: 'bold', color: 'var(--primary)' }}>{result.diagnosis || 'Unknown'}</p>
                    </div>

                    <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem', marginBottom: '2rem' }}>
                        <div style={{ background: 'rgba(255,255,255,0.05)', padding: '1rem', borderRadius: '0.5rem' }}>
                            <p style={{ color: 'var(--text-muted)', fontSize: '0.8rem' }}>Severity</p>
                            <p style={{ fontSize: '1.2rem', fontWeight: 'bold', color: result.details?.severity === 'Severe' ? 'var(--error)' : result.details?.severity === 'Moderate' ? 'var(--warning)' : 'var(--success)' }}>
                                {result.details?.severity || 'N/A'}
                            </p>
                        </div>
                        <div style={{ background: 'rgba(255,255,255,0.05)', padding: '1rem', borderRadius: '0.5rem' }}>
                            <p style={{ color: 'var(--text-muted)', fontSize: '0.8rem' }}>Recurrence Risk</p>
                            <p style={{ fontSize: '1.2rem', fontWeight: 'bold' }}>
                                {result.details?.risk_score !== undefined ? (result.details.risk_score * 100).toFixed(0) + '%' : 'N/A'}
                            </p>
                        </div>
                    </div>

                    <div style={{ marginBottom: '2rem' }}>
                        <p style={{ color: 'var(--text-muted)', fontSize: '0.9rem' }}>Model Confidence</p>
                        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem', marginTop: '0.5rem' }}>
                            <div style={{ flex: 1, height: '8px', background: 'var(--surface-light)', borderRadius: '4px' }}>
                                <div style={{
                                    width: `${result.confidence * 100}%`,
                                    height: '100%',
                                    background: 'linear-gradient(90deg, var(--primary), var(--accent))',
                                    borderRadius: '4px'
                                }}></div>
                            </div>
                            <span style={{ fontWeight: 'bold' }}>{(result.confidence * 100).toFixed(1)}%</span>
                        </div>
                    </div>

                    {result.stone_present && result.details && (
                        <>
                            <div style={{ height: '1px', background: 'var(--glass-border)', margin: '2rem 0' }}></div>
                            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1.5rem' }}>
                                <div>
                                    <p style={{ color: 'var(--text-muted)', fontSize: '0.9rem' }}>Size Category</p>
                                    <p style={{ fontSize: '1.1rem', fontWeight: '600' }}>{result.details.size}</p>
                                </div>
                                <div>
                                    <p style={{ color: 'var(--text-muted)', fontSize: '0.9rem' }}>Location</p>
                                    <p style={{ fontSize: '1.1rem', fontWeight: '600' }}>{result.details.location}</p>
                                </div>
                            </div>
                        </>
                    )}

                    {result.recommendations && result.recommendations.length > 0 && (
                        <div style={{ marginTop: '2rem' }}>
                            <h4 style={{ marginBottom: '1rem' }}>Recommendations</h4>
                            <ul style={{ paddingLeft: '1.5rem', color: 'var(--text-light)' }}>
                                {result.recommendations.map((rec, index) => (
                                    <li key={index} style={{ marginBottom: '0.5rem' }}>{rec}</li>
                                ))}
                            </ul>
                        </div>
                    )}
                </div>
            </div>
        </div>
    );
}
