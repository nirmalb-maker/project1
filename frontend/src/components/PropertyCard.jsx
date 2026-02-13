import React, { useState } from 'react';
import './PropertyCard.css';

const PropertyCard = ({ property }) => {
    const [imgError, setImgError] = useState(false);

    return (
        <div className="property-card">
            <div className="property-image">
                {!imgError ? (
                    <img
                        src={property.image_url}
                        alt={property.title}
                        className="card-img"
                        onError={() => setImgError(true)}
                    />
                ) : (
                    <div className="image-placeholder">
                        {property.property_type}
                    </div>
                )}
            </div>
            <div className="property-details">
                <h3 className="property-title">{property.title}</h3>
                <p className="property-location">{property.city}</p>
                <div className="property-info">
                    <span className="info-badge">{property.property_type}</span>
                    <span className="info-badge">{property.listing_type}</span>
                </div>
                <p className="property-price">₹ {property.price.toLocaleString()}</p>
                <p className="property-desc">{property.description}</p>
                <button className="contact-btn">Contact Owner</button>
            </div>
        </div>
    );
};

export default PropertyCard;
