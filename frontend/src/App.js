import React, { useEffect, useState } from "react";

function App() {
  const [price, setPrice] = useState("Loading...");
  const [status, setStatus] = useState("Stopped");

  const BACKEND = "http://127.0.0.1:8000";

  const fetchPrice = async () => {
    try {
      const res = await fetch(`${BACKEND}/price`);
      const data = await res.json();
      setPrice(data.price);
    } catch (err) {
      setPrice("Backend not reachable");
    }
  };

  const fetchStatus = async () => {
    try {
      const res = await fetch(`${BACKEND}/status`);
      const data = await res.json();
      setStatus(data.status);
    } catch (err) {
      setStatus("Backend not reachable");
    }
  };

  const startBot = async () => {
    await fetch(`${BACKEND}/start`);
    fetchStatus();
  };

  const stopBot = async () => {
    await fetch(`${BACKEND}/stop`);
    fetchStatus();
  };

  useEffect(() => {
    fetchPrice();
    fetchStatus();
  }, []);

  return (
    <div style={{ padding: 40, fontFamily: "Arial" }}>
      <h1>🚀 Crypto Trading Bot</h1>

      <p><b>BTC Price:</b> {price}</p>
      <p><b>Bot Status:</b> {status}</p>

      <button onClick={fetchPrice}>Refresh Price</button>{" "}
      <button onClick={startBot}>Start Bot</button>{" "}
      <button onClick={stopBot}>Stop Bot</button>
    </div>
  );
}

export default App;