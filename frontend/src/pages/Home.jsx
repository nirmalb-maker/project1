import React, { useState, useEffect } from 'react';
import SearchBar from '../components/SearchBar';
import PropertyCard from '../components/PropertyCard';
import api from '../api';
import './Home.css';

const Home = () => {
    const [properties, setProperties] = useState([]);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    const fetchProperties = async (filters = {}) => {
        setLoading(true);
        setError(null);
        try {
            const params = {};
            if (filters.city) params.city = filters.city;
            if (filters.listingType) params.listing_type = filters.listingType;
            if (filters.propertyType) params.property_type = filters.propertyType;
            if (filters.budget) params.max_price = filters.budget;

            const response = await api.get('/properties/', { params });
            setProperties(response.data);
        } catch (err) {
            console.error("Error fetching properties:", err);
            setError("Failed to load properties. Please try again.");
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        // Initial load with default filters
        fetchProperties({ city: 'Bangalore', listingType: 'Rent' });
    }, []);

    const handleSearch = (filters) => {
        fetchProperties(filters);
    };

    return (
        <div className="home-page">
            <div className="hero-section">
                <h1>Find Your Dream Home</h1>
                <p>Search properties for rent and buy in Bangalore and Mumbai</p>
                <button className="cta-btn" onClick={() => window.location.href = '/add-property'}>List Your Property</button>
            </div>

            <SearchBar onSearch={handleSearch} />

            <div className="content-container">
                <h2>Properties ({properties.length})</h2>
                {loading && <p>Loading properties...</p>}
                {error && <p className="error-message">{error}</p>}

                <div className="property-list">
                    {!loading && !error && properties.length === 0 && (
                        <p>No properties found matching your criteria.</p>
                    )}
                    {properties.map(property => (
                        <PropertyCard key={property.id} property={property} />
                    ))}
                </div>
            </div>
        </div>
    );
};

export default Home;
