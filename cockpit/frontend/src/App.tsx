import { BrowserRouter, Routes, Route } from "react-router-dom";
import Dashboard from "./components/Dashboard/Dashboard";
import AlertsList from "./components/Alerts/AlertsList";

function App() {
  return (
    <BrowserRouter>
      <div style={{ fontFamily: "system-ui, sans-serif", padding: "1rem" }}>
        <header>
          <h1>Cockpit</h1>
          <p>Real-time Crisis Management Dashboard</p>
        </header>
        <nav style={{ marginBottom: "1rem" }}>
          <a href="/" style={{ marginRight: "1rem" }}>
            Dashboard
          </a>
          <a href="/alerts">Alerts</a>
        </nav>
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/alerts" element={<AlertsList />} />
        </Routes>
      </div>
    </BrowserRouter>
  );
}

export default App;
