document.addEventListener('DOMContentLoaded', async () => {
    const form = document.getElementById('predictForm');
    const resultArea = document.getElementById('resultArea');
    const priceDisplay = document.getElementById('priceDisplay');
    const btnPredict = document.getElementById('btnPredict');
    const loader = document.getElementById('loader');
    
    // Values for metrics
    const r2Element = document.getElementById('r2Value');
    const maeElement = document.getElementById('maeValue');

    // Fetch metrics on load
    try {
        const response = await fetch('/api/metrics');
        const metrics = await response.json();
        if (!metrics.error) {
            r2Element.textContent = metrics['R2 Score'] || '--';
            maeElement.textContent = metrics['MAE'] || '--';
        }
    } catch (e) {
        console.error('Error fetching metrics:', e);
    }

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        // Show loading state
        btnPredict.disabled = true;
        loader.style.display = 'block';
        
        const formData = {
            MedInc: parseFloat(document.getElementById('MedInc').value),
            HouseAge: parseFloat(document.getElementById('HouseAge').value),
            AveRooms: parseFloat(document.getElementById('AveRooms').value),
            AveBedrms: parseFloat(document.getElementById('AveBedrms').value),
            Population: parseFloat(document.getElementById('Population').value),
            AveOccup: parseFloat(document.getElementById('AveOccup').value),
            Latitude: parseFloat(document.getElementById('Latitude').value),
            Longitude: parseFloat(document.getElementById('Longitude').value)
        };

        try {
            const response = await fetch('/api/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(formData)
            });

            const data = await response.json();

            if (response.ok) {
                // Animate result
                resultArea.classList.add('active');
                animateValue(priceDisplay, 0, data.prediction, 1000);
            } else {
                alert('Error: ' + data.detail);
            }
        } catch (error) {
            alert('Error de conexión con el servidor.');
        } finally {
            btnPredict.disabled = false;
            loader.style.display = 'none';
        }
    });

    function animateValue(obj, start, end, duration) {
        let startTimestamp = null;
        const step = (timestamp) => {
            if (!startTimestamp) startTimestamp = timestamp;
            const progress = Math.min((timestamp - startTimestamp) / duration, 1);
            const current = progress * (end - start) + start;
            obj.innerHTML = `$${current.toFixed(4)}`;
            if (progress < 1) {
                window.requestAnimationFrame(step);
            } else {
                obj.innerHTML = `$${end.toFixed(4)}`;
                // Add secondary display for real USD
                const realPrice = (end * 100000).toLocaleString('en-US', { style: 'currency', currency: 'USD' });
                priceDisplay.innerHTML = realPrice;
            }
        };
        window.requestAnimationFrame(step);
    }
});
