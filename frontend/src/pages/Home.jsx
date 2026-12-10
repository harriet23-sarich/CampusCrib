import Navbar from '../components/Navbar'
import Footer from '../components/Footer'

function Home() {
  return (
    <>
      <Navbar />

      <main>
        <section className="hero" id="home">
          <div className="hero-content">
            <p className="eyebrow">YOUR HOME AWAY FROM HOME</p>

            <h1>
              Find a place to call
              <span> home.</span>
            </h1>

            <p className="hero-description">
              Discover affordable and comfortable student accommodation.
              Connect with landlords and find a space that suits your needs.
            </p>

            <div className="hero-actions">
              <a href="/properties" className="primary-btn">
                Explore Properties
              </a>

              <a href="/register" className="secondary-btn">
                Get Started
              </a>
            </div>
          </div>

          <div className="hero-image">
            <div className="image-placeholder">
              <span>🏡</span>
              <h2>Your next home starts here</h2>
              <p>Comfort, convenience and community.</p>
            </div>
          </div>
        </section>

        <section className="about-section" id="about">
          <p className="eyebrow">ABOUT CAMPUSCRIB</p>

          <h2>Accommodation made easier for students.</h2>

          <p>
            CampusCrib connects students searching for accommodation
            with landlords offering available rental properties.
            Browse listings, view property details and send requests
            conveniently from one platform.
          </p>
        </section>

        <section className="properties-section">
          <p className="eyebrow">EXPLORE ACCOMMODATION</p>

          <h2>Find a space that suits you</h2>

          <div className="property-categories">
            <div className="category-card">
              <span>🛏️</span>
              <h3>Single Rooms</h3>
              <p>Simple and affordable living spaces.</p>
            </div>

            <div className="category-card">
              <span>🏠</span>
              <h3>Bed Sitters</h3>
              <p>Comfortable spaces with extra privacy.</p>
            </div>

            <div className="category-card">
              <span>🏢</span>
              <h3>Hostels</h3>
              <p>Convenient accommodation for students.</p>
            </div>

            <div className="category-card">
              <span>🏡</span>
              <h3>Apartments</h3>
              <p>More space for independent living.</p>
            </div>
          </div>
        </section>

        <section className="cta-section">
          <h2>Ready to find your next home?</h2>
          <p>Start exploring student accommodation with CampusCrib.</p>
          <a href="/properties" className="primary-btn">
            Find Accommodation
          </a>
        </section>
      </main>

      <Footer />
    </>
  )
}

export default Home
