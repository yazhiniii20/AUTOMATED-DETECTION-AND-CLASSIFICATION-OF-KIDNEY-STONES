import React from 'react';

export default function Education() {
    return (
        <div className="animate-fade-in">
            <div className="glass-panel" style={{ padding: '3rem', marginBottom: '2rem', background: 'linear-gradient(135deg, rgba(99, 102, 241, 0.2), rgba(139, 92, 246, 0.2))' }}>
                <h1>Understanding Kidney Stones</h1>
                <p style={{ fontSize: '1.2rem', maxWidth: '800px', marginTop: '1rem' }}>
                    Kidney stones (renal lithiasis, nephrolithiasis) are hard deposits made of minerals and salts that form inside your kidneys.
                </p>
            </div>

            <div className="grid-layout">
                <div className="glass-panel" style={{ padding: '2rem' }}>
                    <h3 style={{ color: 'var(--primary)', marginBottom: '1rem' }}>Common Types</h3>
                    <ul style={{ paddingLeft: '1.5rem', lineHeight: '1.8' }}>
                        <li><strong>Calcium Oxalate:</strong> The most common type. Created when calcium combines with oxalate in urine.</li>
                        <li><strong>Uric Acid:</strong> More common in men, occurring in people who don't drink enough fluids or eat a high-protein diet.</li>
                        <li><strong>Struvite:</strong> Form in response to an infection, such as a urinary tract infection.</li>
                        <li><strong>Cystine:</strong> Rare, form in people with a hereditary disorder that causes the kidneys to excrete too much of a specific amino acid.</li>
                    </ul>
                </div>

                <div className="glass-panel" style={{ padding: '2rem' }}>
                    <h3 style={{ color: 'var(--secondary)', marginBottom: '1rem' }}>Prevention</h3>
                    <ul style={{ paddingLeft: '1.5rem', lineHeight: '1.8' }}>
                        <li><strong>Drink Water:</strong> Drinking enough fluids is the most important way to prevent kidney stones.</li>
                        <li><strong>Eat Fewer Oxalate-Rich Foods:</strong> Rhubarb, beets, okra, spinach, Swiss chard, sweet potatoes, nuts, tea, chocolate, and soy products.</li>
                        <li><strong>Choose a Diet Low in Salt and Animal Protein:</strong> Reduce the amount of salt you eat and choose non-animal protein sources.</li>
                    </ul>
                </div>
            </div>
        </div>
    );
}
