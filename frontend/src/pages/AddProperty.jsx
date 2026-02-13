import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import api from '../api';
import './AddProperty.css';

const AddProperty = () => {
    const navigate = useNavigate();
    const [formData, setFormData] = useState({
        title: '',
        description: '',
        price: '',
        city: 'Bangalore',
        property_type: 'Flat',
        listing_type: 'Rent',
        image_url: ''
    });
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    const handleChange = (e) => {
        const { name, value } = e.target;
        setFormData(prev => ({
            ...prev,
            [name]: value
        }));
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        setError(null);

        // Validation
        if (!formData.title || !formData.price) {
            setError("Title and Price are required.");
            setLoading(false);
            return;
        }

        try {
            const payload = {
                ...formData,
                price: parseFloat(formData.price)
            };
            await api.post('/properties/', payload);
            navigate('/');
        } catch (err) {
            console.error("Error adding property:", err);
            setError("Failed to add property. Please try again.");
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="add-property-container">
            <h2>List Your Property</h2>
            {error && <div className="error-message">{error}</div>}
            <form onSubmit={handleSubmit} className="add-property-form">
                <div className="form-group">
                    <label>Property Title *</label>
                    <input
                        type="text"
                        name="title"
                        value={formData.title}
                        onChange={handleChange}
                        placeholder="e.g. Spacious 2 BHK in Indiranagar"
                        required
                    />
                </div>

                <div className="form-group">
                    <label>Description</label>
                    <textarea
                        name="description"
                        value={formData.description}
                        onChange={handleChange}
                        placeholder="Describe the property..."
                        rows="4"
                    ></textarea>
                </div>

                <div className="form-group">
                    <label>Price (₹) *</label>
                    <input
                        type="number"
                        name="price"
                        value={formData.price}
                        onChange={handleChange}
                        placeholder="e.g. 25000"
                        required
                        min="0"
                    />
                </div>

                <div className="form-row">
                    <div className="form-group half">
                        <label>City</label>
                        <select name="city" value={formData.city} onChange={handleChange}>
                            <option value="Bangalore">Bangalore</option>
                            <option value="Mumbai">Mumbai</option>
                        </select>
                    </div>

                    <div className="form-group half">
                        <label>Property Type</label>
                        <select name="property_type" value={formData.property_type} onChange={handleChange}>
                            <option value="Flat">Flat</option>
                            <option value="House">House</option>
                        </select>
                    </div>
                </div>

                <div className="form-group">
                    <label>Listing Type</label>
                    <select name="listing_type" value={formData.listing_type} onChange={handleChange}>
                        <option value="Rent">Rent</option>
                        <option value="Buy">Buy</option>
                    </select>
                </div>

                <div className="form-group">
                    <label>Image URL</label>
                    <input
                        type="url"
                        name="image_url"
                        value={formData.image_url}
                        onChange={handleChange}
                        placeholder="https://example.com/image.jpg"
                    />
                </div>

                <button type="submit" className="submit-btn" disabled={loading}>
                    {loading ? 'Submitting...' : 'Post Property'}
                </button>
            </form>
        </div>
    );
};

export default AddProperty;
