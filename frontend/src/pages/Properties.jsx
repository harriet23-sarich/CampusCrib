import { useEffect, useState } from 'react'
import Navbar from '../components/Navbar'
import Footer from '../components/Footer'
import './Properties.css'

const API_URL = 'http://localhost:8000/api/properties/properties/'

function Properties() {
  const [properties, setProperties] = useState([])
  const [search, setSearch] = useState('')
  const [houseType, setHouseType] = useState('ALL')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    const fetchProperties = async () => {
      try {
        const response = await fetch(API_URL, {
          method: 'GET',
          credentials: 'include',
          headers: {
            Accept: 'application/json',
          },
        })

        if (response.status === 403 || response.status === 401) {
          throw new Error('Please log in to view available properties.')
        }

        if (!response.ok) {
          throw new Error('Unable to load properties. Please try again.')
        }

        const data = await response.json()

        setProperties(Array.isArray(data) ? data : data.results || [])
      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }

    fetchProperties()
  }, [])

  const filteredProperties = properties.filter((property) => {
    const matchesSearch =
      property.title.toLowerCase().includes(search.toLowerCase()) ||
      property.location.toLowerCase().includes(search.toLowerCase())

    const matchesType =
      houseType === 'ALL' || property.house_type === houseType

    return matchesSearch && matchesType
  })

  const getImageUrl = (image) => {
    if (!image?.image) return null

    if (image.image.startsWith('http')) {
      return image.image
    }

    return `http://localhost:8000${image.image}`
  }

  const formatHouseType = (type) => {
    return type
      ?.replaceAll('_', ' ')
      .toLowerCase()
      .replace(/\b\w/g, (letter) => letter.toUpperCase())
  }

  return (
    <>
      <Navbar />

      <section className="properties-section">
        <div className="section-heading">
          <span className="eyebrow">Find Your Space</span>
          <h2>Available Student Accommodation</h2>
          <p>
            Explore accommodation options near your university
            and find a place that feels like home.
          </p>
        </div>

        <div className="property-search">
          <input
            type="search"
            placeholder="Search by property name or location..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            aria-label="Search properties"
          />

          <select
            value={houseType}
            onChange={(e) => setHouseType(e.target.value)}
            aria-label="Filter by accommodation type"
          >
            <option value="ALL">All Accommodation</option>
            <option value="SINGLE_ROOM">Single Room</option>
            <option value="BEDSITTER">Bedsitter</option>
            <option value="HOSTEL_ROOM">Hostel Room</option>
            <option value="ONE_BEDROOM">One Bedroom</option>
            <option value="TWO_BEDROOM">Two Bedroom</option>
          </select>
        </div>

        {loading && (
          <p className="property-message">Loading available properties...</p>
        )}

        {error && (
          <p className="property-error" role="alert">{error}</p>
        )}

        {!loading && !error && (
          <>
            <div className="properties-results-heading">
              <h3>Explore Properties</h3>
              <span>{filteredProperties.length} properties found</span>
            </div>

            {filteredProperties.length > 0 ? (
              <div className="properties-grid">
                {filteredProperties.map((property) => (
                  <article className="property-card" key={property.id}>
                    <div className="property-image">
                      {property.images?.length > 0 ? (
                        <img
                          src={getImageUrl(property.images[0])}
                          alt={property.title}
                          loading="lazy"
                        />
                      ) : (
                        <div className="property-no-image">
                          No photo available
                        </div>
                      )}

                      <span className="property-type">
                        {formatHouseType(property.house_type)}
                      </span>
                    </div>

                    <div className="property-card-content">
                      <h3>{property.title}</h3>

                      <p className="property-location">
                        {property.location}
                      </p>

                      <p className="property-description">
                        {property.description}
                      </p>

                      <div className="property-details">
                        {property.bedrooms > 0 && (
                          <span>{property.bedrooms} Bedrooms</span>
                        )}

                        {property.number_of_beds > 0 && (
                          <span>{property.number_of_beds} Beds</span>
                        )}
                      </div>

                      <div className="property-card-footer">
                        <div className="property-rent">
                          <strong>
                            KSh {Number(property.rent).toLocaleString('en-KE')}
                          </strong>
                          <span>per month</span>
                        </div>

                        <span className="property-available">
                          Available
                        </span>
                      </div>
                    </div>
                  </article>
                ))}
              </div>
            ) : (
              <div className="property-message">
                No properties match your search. Try another search or filter.
              </div>
            )}
          </>
        )}
      </section>

      <Footer />
    </>
  )
}

export default Properties

