import React, { useEffect, useState } from 'react';

export default function Profile({ token, onLogout }) {
    const [user, setUser] = useState(null);
    const [error, setError] = useState(null);

    useEffect(() => {
        fetch('http://localhost:8000/users/me', {
            headers: {
                'Authorization': `Bearer ${token}`
            }
        })
            .then(res => {
                if (res.status === 401) {
                    // Token is invalid or expired
                    setError('Session expired. Please login again.');
                    setTimeout(() => onLogout(), 2000);
                    return null;
                }
                return res.json();
            })
            .then(data => {
                if (data) {
                    setUser(data);
                }
            })
            .catch(err => {
                console.error(err);
                setError('Failed to load profile');
            });
    }, [token, onLogout]);

    if (error) return <div className="glass-panel" style={{ padding: '2rem', color: 'var(--error)' }}>{error}</div>;
    if (!user) return <div className="glass-panel" style={{ padding: '2rem' }}>Loading profile...</div>;

    return (
        <div className="animate-fade-in">
            <h2 style={{ marginBottom: '2rem' }}>Patient Profile</h2>

            <div className="glass-panel" style={{ padding: '2rem', marginBottom: '2rem' }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: '2rem' }}>
                    <div style={{
                        width: '100px',
                        height: '100px',
                        borderRadius: '50%',
                        background: 'linear-gradient(135deg, var(--primary), var(--secondary))',
                        display: 'flex',
                        alignItems: 'center',
                        justifyContent: 'center',
                        fontSize: '2.5rem',
                        fontWeight: 'bold',
                        color: 'white'
                    }}>
                        {user.full_name?.charAt(0) || 'U'}
                    </div>
                    <div>
                        <h3 style={{ fontSize: '1.8rem', marginBottom: '0.5rem' }}>{user.full_name}</h3>
                        <p style={{ color: 'var(--text-muted)' }}>{user.email}</p>
                        <div style={{ display: 'flex', gap: '1rem', marginTop: '1rem' }}>
                            <span style={{ background: 'rgba(255,255,255,0.1)', padding: '0.25rem 0.75rem', borderRadius: '1rem' }}>Age: {user.age}</span>
                            <span style={{ background: 'rgba(255,255,255,0.1)', padding: '0.25rem 0.75rem', borderRadius: '1rem' }}>Gender: {user.gender}</span>
                        </div>
                    </div>
                </div>
            </div>

            <div className="grid-layout">
                <div className="glass-panel" style={{ padding: '2rem' }}>
                    <h3 style={{ marginBottom: '1rem', color: 'var(--primary)' }}>Personalized Recommendations</h3>
                    <p style={{ color: 'var(--text-muted)', marginBottom: '1rem' }}>Based on your profile and scan history:</p>
                    <ul style={{ paddingLeft: '1.5rem', lineHeight: '1.8' }}>
                        <li>Maintain daily water intake of at least 3 liters.</li>
                        <li>Schedule annual kidney function tests.</li>
                        <li>Monitor blood pressure regularly.</li>
                    </ul>
                </div>

                <div className="glass-panel" style={{ padding: '2rem' }}>
                    <h3 style={{ marginBottom: '1rem', color: 'var(--secondary)' }}>Account Settings</h3>
                    <button className="glass-button" style={{ width: '100%', marginBottom: '1rem', background: 'var(--surface-light)', boxShadow: 'none' }}>Edit Profile</button>
                    <button className="glass-button" onClick={onLogout} style={{ width: '100%', background: 'rgba(239, 68, 68, 0.2)', color: 'var(--error)', boxShadow: 'none' }}>Sign Out</button>
                </div>
            </div>
        </div>
    );
}
