import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import Home from './pages/Home';
import AddProperty from './pages/AddProperty';
import './App.css';

function App() {
  return (
    <Router>
      <div className="App">
        <header className="app-header">
          <div className="logo">M-Bricks</div>
          <nav>
            <Link to="/">Home</Link>
            <Link to="/add-property">Post Property</Link>
            <a href="#">About</a>
            <a href="#">Contact</a>
          </nav>
        </header>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/add-property" element={<AddProperty />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
