function shareLocation(type, id) {
    if (!navigator.geolocation) {
        alert('Geolocation is not supported by your browser');
        return;
    }

    const button = document.getElementById(`location-btn-${type}-${id}`);
    if (button) {
        button.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Getting location...';
        button.disabled = true;
    }

    navigator.geolocation.getCurrentPosition(
        function(position) {
            const latitude = position.coords.latitude;
            const longitude = position.coords.longitude;

            const endpoint = type === 'donor' 
                ? `/api/update_donor_location/${id}` 
                : `/api/update_recipient_location/${id}`;

            fetch(endpoint, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    latitude: latitude,
                    longitude: longitude
                })
            })
            .then(response => response.json())
            .then(data => {
                if (data.error) {
                    alert('Error: ' + data.error);
                } else {
                    alert('Location updated successfully!\nLatitude: ' + data.latitude.toFixed(6) + '\nLongitude: ' + data.longitude.toFixed(6));
                    location.reload();
                }
            })
            .catch(error => {
                alert('Error updating location: ' + error);
            })
            .finally(() => {
                if (button) {
                    button.innerHTML = '<i class="fas fa-map-marker-alt"></i> Share Location';
                    button.disabled = false;
                }
            });
        },
        function(error) {
            let errorMsg = 'Unable to get your location';
            switch(error.code) {
                case error.PERMISSION_DENIED:
                    errorMsg = 'Location permission denied. Please enable location access in your browser settings.';
                    break;
                case error.POSITION_UNAVAILABLE:
                    errorMsg = 'Location information is unavailable.';
                    break;
                case error.TIMEOUT:
                    errorMsg = 'The request to get your location timed out.';
                    break;
            }
            alert(errorMsg);
            
            if (button) {
                button.innerHTML = '<i class="fas fa-map-marker-alt"></i> Share Location';
                button.disabled = false;
            }
        },
        {
            enableHighAccuracy: true,
            timeout: 10000,
            maximumAge: 0
        }
    );
}
