import React, { useState } from 'react';

export default function UploadZone({ onAnalyze, token }) {
    const [dragActive, setDragActive] = useState(false);
    const [file, setFile] = useState(null);
    const [loading, setLoading] = useState(false);

    const handleDrag = (e) => {
        e.preventDefault();
        e.stopPropagation();
        if (e.type === "dragenter" || e.type === "dragover") {
            setDragActive(true);
        } else if (e.type === "dragleave") {
            setDragActive(false);
        }
    };

    const handleDrop = (e) => {
        e.preventDefault();
        e.stopPropagation();
        setDragActive(false);
        if (e.dataTransfer.files && e.dataTransfer.files[0]) {
            setFile(e.dataTransfer.files[0]);
        }
    };

    const handleChange = (e) => {
        if (e.target.files && e.target.files[0]) {
            setFile(e.target.files[0]);
        }
    };

    const handleSubmit = async () => {
        if (!file) return;
        setLoading(true);

        const formData = new FormData();
        formData.append("file", file);

        try {
            const response = await fetch("http://localhost:8000/analyze", {
                method: "POST",
                headers: {
                    'Authorization': `Bearer ${token}`
                },
                body: formData,
            });

            if (response.status === 401) {
                alert("Session expired. Please login again.");
                return;
            }

            const data = await response.json();
            onAnalyze(data);
        } catch (error) {
            console.error("Error uploading file:", error);
            alert("Error analyzing image. Make sure backend is running.");
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="glass-panel animate-fade-in" style={{ padding: '3rem', textAlign: 'center', maxWidth: '600px', margin: '0 auto' }}>
            <h2 style={{ marginBottom: '1rem' }}>Upload Medical Scan</h2>
            <p style={{ color: 'var(--text-muted)', marginBottom: '2rem' }}>
                Upload a CT, X-ray, or Ultrasound image for automated kidney stone detection.
            </p>

            <div
                onDragEnter={handleDrag}
                onDragLeave={handleDrag}
                onDragOver={handleDrag}
                onDrop={handleDrop}
                style={{
                    border: `2px dashed ${dragActive ? 'var(--primary)' : 'var(--surface-light)'}`,
                    borderRadius: '1rem',
                    padding: '4rem 2rem',
                    background: dragActive ? 'rgba(99, 102, 241, 0.1)' : 'rgba(255,255,255,0.02)',
                    transition: 'all 0.3s ease',
                    marginBottom: '2rem',
                    cursor: 'pointer',
                    position: 'relative'
                }}
            >
                <input
                    type="file"
                    id="file-upload"
                    style={{ display: 'none' }}
                    onChange={handleChange}
                    accept="image/*"
                />
                <label htmlFor="file-upload" style={{ cursor: 'pointer', width: '100%', height: '100%', display: 'block' }}>
                    {file ? (
                        <div>
                            <div style={{ fontSize: '3rem', marginBottom: '1rem' }}>📄</div>
                            <p style={{ fontWeight: '600' }}>{file.name}</p>
                            <p style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>{(file.size / 1024 / 1024).toFixed(2)} MB</p>
                        </div>
                    ) : (
                        <div>
                            <div style={{ fontSize: '3rem', marginBottom: '1rem', opacity: 0.8 }}>☁️</div>
                            <p style={{ fontSize: '1.1rem', marginBottom: '0.5rem' }}>Drag and drop or click to upload</p>
                            <p style={{ fontSize: '0.9rem', color: 'var(--text-muted)' }}>Supports JPG, PNG, DICOM</p>
                        </div>
                    )}
                </label>
            </div>

            <button
                className="glass-button"
                onClick={handleSubmit}
                disabled={!file || loading}
                style={{ opacity: !file || loading ? 0.5 : 1, width: '100%', fontSize: '1.1rem' }}
            >
                {loading ? "Processing with MobileNetV3..." : "Start Analysis"}
            </button>
        </div>
    );
}
