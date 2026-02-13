import React, { useState } from 'react';
import './SearchBar.css';

const SearchBar = ({ onSearch }) => {
    const [city, setCity] = useState('Bangalore');
    const [listingType, setListingType] = useState('Rent');
    const [propertyType, setPropertyType] = useState('Flat');
    const [budget, setBudget] = useState('');

    const handleSearch = () => {
        onSearch({ city, listingType, propertyType, budget });
    };

    return (
        <div className="search-bar-container">
            <div className="search-tabs">
                <button
                    className={listingType === 'Buy' ? 'active' : ''}
                    onClick={() => setListingType('Buy')}
                >
                    Buy
                </button>
                <button
                    className={listingType === 'Rent' ? 'active' : ''}
                    onClick={() => setListingType('Rent')}
                >
                    Rent
                </button>
            </div>

            <div className="search-inputs">
                <div className="input-group">
                    <label>City</label>
                    <select value={city} onChange={(e) => setCity(e.target.value)}>
                        <option value="Bangalore">Bangalore</option>
                        <option value="Mumbai">Mumbai</option>
                    </select>
                </div>

                <div className="input-group">
                    <label>Property Type</label>
                    <select value={propertyType} onChange={(e) => setPropertyType(e.target.value)}>
                        <option value="Flat">Flat</option>
                        <option value="House">House</option>
                    </select>
                </div>

                <div className="input-group">
                    <label>Budget (Max)</label>
                    <input
                        type="number"
                        placeholder="Enter budget"
                        value={budget}
                        onChange={(e) => setBudget(e.target.value)}
                    />
                </div>

                <button className="search-btn" onClick={handleSearch}>
                    Search
                </button>
            </div>
        </div>
    );
};

export default SearchBar;
