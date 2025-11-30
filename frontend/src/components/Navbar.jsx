import kidneyLogo from '../assets/kidney.png';

export default function Navbar({ setView, currentView, token, onLogout }) {
  const navItems = [
    { id: 'home', label: 'Home' },
    { id: 'analyze', label: 'Analyze' },
    { id: 'history', label: 'History' },
    { id: 'education', label: 'Education' },
  ];

  return (
    <nav className="glass-panel" style={{ marginBottom: '2rem', padding: '1rem 2rem', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: '1rem', cursor: 'pointer' }} onClick={() => setView('home')}>
        <img src={kidneyLogo} alt="Kidney Sense Logo" style={{ width: '40px', height: '40px', objectFit: 'contain' }} />
        <h2 style={{ fontSize: '1.5rem', fontWeight: '800', background: 'linear-gradient(to right, #fff, #ccc)', WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent' }}>Kidney Sense</h2>
      </div>

      <div style={{ display: 'flex', gap: '1rem', alignItems: 'center' }}>
        {navItems.map((item) => (
          <button
            key={item.id}
            onClick={() => setView(item.id)}
            style={{
              background: currentView === item.id ? 'rgba(255,255,255,0.1)' : 'none',
              border: 'none',
              color: currentView === item.id ? 'var(--text)' : 'var(--text-muted)',
              cursor: 'pointer',
              fontSize: '0.95rem',
              padding: '0.5rem 1rem',
              borderRadius: '0.5rem',
              transition: 'all 0.2s'
            }}
          >
            {item.label}
          </button>
        ))}

        <div style={{ width: '1px', height: '24px', background: 'var(--glass-border)', margin: '0 0.5rem' }}></div>

        {token ? (
          <>
            <button
              onClick={() => setView('profile')}
              style={{
                background: currentView === 'profile' ? 'rgba(255,255,255,0.1)' : 'none',
                border: 'none',
                color: 'var(--text)',
                cursor: 'pointer',
                fontSize: '0.95rem',
                padding: '0.5rem 1rem',
                borderRadius: '0.5rem'
              }}
            >
              Profile
            </button>
          </>
        ) : (
          <button
            onClick={() => setView('login')}
            className="glass-button"
            style={{ padding: '0.5rem 1.5rem', fontSize: '0.9rem' }}
          >
            Login
          </button>
        )}
      </div>
    </nav>
  );
}
