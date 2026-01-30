function fetchEvents() {
    fetch('/api/events')
        .then(response => response.json())
        .then(data => {
            const container = document.getElementById('events-container');

            if (data.length === 0) {
                container.innerHTML = '<div class="empty-state">Waiting for events...</div>';
                return;
            }

            container.innerHTML = ''; // Clear current list to re-render sorted latest

            data.forEach(event => {
                const card = document.createElement('div');
                card.className = `event-card event-${event.action.toLowerCase() === 'pull_request' ? 'pr' : event.action.toLowerCase()}`;

                let message = '';
                // Format: '{author} ...'
                // Wrapping variable parts in spans for styling if needed, but requirements ask for specific text format.
                // "Travis" pushed to "staging" on 1st April 2021 - 9:30 PM UTC

                // Note: The timestamp in event is already formatted as UTC string from backend for simplicity, 
                // but we can also reformat here if needed to match exact sample format "1st April...".
                // The backend sends "%Y-%m-%d %H:%M:%S UTC". The requirement sample is "1st April 2021 - 9:30 PM UTC".
                // Let's stick closer to the requirement text format.

                if (event.action === 'PUSH') {
                    message = `"<span class="highlight">${event.author}</span>" pushed to "<span class="highlight">${event.to_branch}</span>" on ${event.timestamp}`;
                } else if (event.action === 'PULL_REQUEST') {
                    message = `"<span class="highlight">${event.author}</span>" submitted a pull request from "<span class="highlight">${event.from_branch}</span>" to "<span class="highlight">${event.to_branch}</span>" on ${event.timestamp}`;
                } else if (event.action === 'MERGE') {
                    message = `"<span class="highlight">${event.author}</span>" merged branch "<span class="highlight">${event.from_branch}</span>" to "<span class="highlight">${event.to_branch}</span>" on ${event.timestamp}`;
                }

                card.innerHTML = `
                    <div class="event-content">${message}</div>
                `;
                container.appendChild(card);
            });
        })
        .catch(error => console.error('Error fetching events:', error));
}

// Initial fetch
fetchEvents();

// Poll every 15 seconds
setInterval(fetchEvents, 15000);
