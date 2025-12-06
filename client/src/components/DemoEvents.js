// src/components/DemoEvents.js
import React, { useEffect, useState } from "react";

function DemoEvents() {
  const [events, setEvents] = useState([]);

  useEffect(() => {
    const fetchEvents = async () => {
      try {
        const res = await fetch("http://localhost:8000/api/demo-events/");
        const data = await res.json();
        setEvents(data);
      } catch (err) {
        console.error(err);
      }
    };

    fetchEvents();

    // Optional: refresh every 5 seconds
    const interval = setInterval(fetchEvents, 5000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div>
      <h2>Recent Demo Events</h2>
      <ul>
        {events.map((e, idx) => (
          <li key={idx}>
            {e.timestamp}: {e.event_name} — Wallet: {e.wallet}, Amount: {e.amount}
          </li>
        ))}
      </ul>
    </div>
  );
}

export default DemoEvents;
