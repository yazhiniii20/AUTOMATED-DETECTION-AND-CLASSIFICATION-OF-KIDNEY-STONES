import React, { useState, useEffect } from 'react';
import Navbar from './components/Navbar';
import UploadZone from './components/UploadZone';
import ResultsViewer from './components/ResultsViewer';
import Dashboard from './components/Dashboard';
import Education from './components/Education';
import Login from './components/Auth/Login';
import Register from './components/Auth/Register';
import Profile from './components/Profile';

function App() {
  const [view, setView] = useState('home');
  const [analysisResult, setAnalysisResult] = useState(null);
  const [token, setToken] = useState(localStorage.getItem('token'));

  useEffect(() => {
    if (token) {
      localStorage.setItem('token', token);
    } else {
      localStorage.removeItem('token');
    }
  }, [token]);

  const handleLogin = (newToken) => {
    setToken(newToken);
    setView('home');
  };

  const handleLogout = () => {
    setToken(null);
    setView('login');
  };

  const handleAnalyze = (result) => {
    setAnalysisResult(result);
    setView('results');
  };

  const renderView = () => {
    switch (view) {
      case 'home':
        return (
          <div className="animate-fade-in" style={{ textAlign: 'center', padding: '4rem 0' }}>
            <h1 style={{ fontSize: '3.5rem', marginBottom: '1.5rem' }}>
              Advanced Kidney Stone Detection
            </h1>
            <p style={{ fontSize: '1.2rem', color: 'var(--text-muted)', maxWidth: '700px', margin: '0 auto 3rem' }}>
              Utilizing state-of-the-art Deep Learning (MobileNetV3 & U-Net) to detect, segment, and classify kidney stones with high precision.
            </p>
            <div style={{ display: 'flex', gap: '1rem', justifyContent: 'center' }}>
              <button
                className="glass-button"
                onClick={() => setView(token ? 'analyze' : 'login')}
                style={{ fontSize: '1.1rem', padding: '1rem 2.5rem' }}
              >
                Start Diagnosis
              </button>
              <button
                className="glass-button"
                onClick={() => setView('education')}
                style={{ fontSize: '1.1rem', padding: '1rem 2.5rem', background: 'var(--surface-light)', boxShadow: 'none' }}
              >
                Learn More
              </button>
            </div>

            <div className="grid-layout" style={{ marginTop: '5rem', textAlign: 'left' }}>
              <div className="glass-panel" style={{ padding: '2rem' }}>
                <div style={{ fontSize: '2rem', marginBottom: '1rem' }}>⚡</div>
                <h3>Fast Analysis</h3>
                <p style={{ color: 'var(--text-muted)' }}>Real-time processing using optimized MobileNetV3 architecture.</p>
              </div>
              <div className="glass-panel" style={{ padding: '2rem' }}>
                <div style={{ fontSize: '2rem', marginBottom: '1rem' }}>🎯</div>
                <h3>Precise Segmentation</h3>
                <p style={{ color: 'var(--text-muted)' }}>Pixel-perfect stone localization with U-Net segmentation.</p>
              </div>
              <div className="glass-panel" style={{ padding: '2rem' }}>
                <div style={{ fontSize: '2rem', marginBottom: '1rem' }}>📊</div>
                <h3>Comprehensive Reports</h3>
                <p style={{ color: 'var(--text-muted)' }}>Detailed classification of stone type, size, and location.</p>
              </div>
            </div>
          </div>
        );
      case 'analyze':
        return token ? <UploadZone onAnalyze={handleAnalyze} token={token} /> : <Login onLogin={handleLogin} setView={setView} />;
      case 'results':
        return token ? <ResultsViewer result={analysisResult} onReset={() => setView('analyze')} token={token} /> : <Login onLogin={handleLogin} setView={setView} />;
      case 'history':
        return token ? <Dashboard token={token} /> : <Login onLogin={handleLogin} setView={setView} />;
      case 'education':
        return <Education />;
      case 'login':
        return <Login onLogin={handleLogin} setView={setView} />;
      case 'register':
        return <Register setView={setView} />;
      case 'profile':
        return token ? <Profile token={token} onLogout={handleLogout} /> : <Login onLogin={handleLogin} setView={setView} />;
      default:
        return <UploadZone onAnalyze={handleAnalyze} token={token} />;
    }
  };

  return (
    <div className="app">
      <Navbar setView={setView} currentView={view} token={token} onLogout={handleLogout} />
      <main className="container">
        {renderView()}
      </main>
    </div>
  );
}

export default App;
