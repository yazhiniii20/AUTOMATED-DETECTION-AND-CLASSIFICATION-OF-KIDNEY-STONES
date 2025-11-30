import React, { useEffect, useState } from 'react';

export default function Dashboard({ token }) {
    const [metrics, setMetrics] = useState(null);
    const [history, setHistory] = useState([]);

    useEffect(() => {
        // Metrics are public for now, but history is private
        fetch("http://localhost:8000/metrics")
            .then(res => res.json())
            .then(data => setMetrics(data))
            .catch(err => console.error("Failed to fetch metrics", err));

        if (token) {
            fetch("http://localhost:8000/history", {
                headers: {
                    'Authorization': `Bearer ${token}`
                }
            })
                .then(res => res.json())
                .then(data => setHistory(data))
                .catch(err => console.error("Failed to fetch history", err));
        }
    }, [token]);

    if (!metrics) return <div className="glass-panel" style={{ padding: '2rem', textAlign: 'center' }}>Loading dashboard data...</div>;

    return (
        <div className="animate-fade-in">
            <h2 style={{ marginBottom: '2rem' }}>Model Performance Dashboard</h2>

            {/* Metrics Cards */}
            <div className="grid-layout" style={{ marginBottom: '3rem' }}>
                <div className="glass-panel" style={{ padding: '1.5rem' }}>
                    <p style={{ color: 'var(--text-muted)' }}>Model Accuracy</p>
                    <p style={{ fontSize: '2.5rem', fontWeight: 'bold', color: 'var(--success)' }}>{(metrics.accuracy * 100).toFixed(1)}%</p>
                    <p style={{ fontSize: '0.9rem', color: 'var(--text-muted)' }}>MobileNetV3 Validation</p>
                </div>
                <div className="glass-panel" style={{ padding: '1.5rem' }}>
                    <p style={{ color: 'var(--text-muted)' }}>Total Scans Processed</p>
                    <p style={{ fontSize: '2.5rem', fontWeight: 'bold', color: 'var(--primary)' }}>{metrics.total_scans}</p>
                    <p style={{ fontSize: '0.9rem', color: 'var(--text-muted)' }}>Since deployment</p>
                </div>
                <div className="glass-panel" style={{ padding: '1.5rem' }}>
                    <p style={{ color: 'var(--text-muted)' }}>Stones Detected</p>
                    <p style={{ fontSize: '2.5rem', fontWeight: 'bold', color: 'var(--warning)' }}>{metrics.stones_detected}</p>
                    <p style={{ fontSize: '0.9rem', color: 'var(--text-muted)' }}>Positive cases</p>
                </div>
            </div>

            <h2 style={{ marginBottom: '2rem' }}>My Scan History</h2>
            <div className="glass-panel" style={{ overflow: 'hidden' }}>
                <table style={{ width: '100%', borderCollapse: 'collapse' }}>
                    <thead>
                        <tr style={{ borderBottom: '1px solid var(--glass-border)', textAlign: 'left', background: 'rgba(255,255,255,0.05)' }}>
                            <th style={{ padding: '1rem' }}>Date</th>
                            <th style={{ padding: '1rem' }}>Result</th>
                            <th style={{ padding: '1rem' }}>Type</th>
                            <th style={{ padding: '1rem' }}>Severity</th>
                            <th style={{ padding: '1rem' }}>Confidence</th>
                        </tr>
                    </thead>
                    <tbody>
                        {history.map((scan) => (
                            <tr key={scan.id} style={{ borderBottom: '1px solid var(--glass-border)' }}>
                                <td style={{ padding: '1rem' }}>{new Date(scan.upload_date).toLocaleDateString()}</td>
                                <td style={{ padding: '1rem' }}>
                                    <span style={{
                                        padding: '0.25rem 0.75rem',
                                        borderRadius: '1rem',
                                        background: scan.stone_present === 'Present' ? 'rgba(239, 68, 68, 0.2)' : 'rgba(16, 185, 129, 0.2)',
                                        color: scan.stone_present === 'Present' ? 'var(--error)' : 'var(--success)',
                                        fontSize: '0.85rem'
                                    }}>
                                        {scan.stone_present}
                                    </span>
                                </td>
                                <td style={{ padding: '1rem' }}>{scan.stone_type || '-'}</td>
                                <td style={{ padding: '1rem' }}>{scan.severity || '-'}</td>
                                <td style={{ padding: '1rem' }}>{(scan.confidence_score * 100).toFixed(1)}%</td>
                            </tr>
                        ))}
                        {history.length === 0 && (
                            <tr>
                                <td colSpan="5" style={{ padding: '2rem', textAlign: 'center', color: 'var(--text-muted)' }}>
                                    {token ? "No scans recorded yet." : "Please login to view your history."}
                                </td>
                            </tr>
                        )}
                    </tbody>
                </table>
            </div>
        </div>
    );
}
