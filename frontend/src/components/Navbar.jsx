
import { Link } from 'react-router-dom'

function Navbar() {
  return (
    <nav className="navbar">
      <Link to="/" className="logo">
        Campus<span>Crib</span>
      </Link>

      <div className="nav-links">
        <Link to="/">Home</Link>
        <Link to="/properties">Find Accommodation</Link>
        <a href="/#about">About Us</a>
        <a href="/#contact">Contact</a>
      </div>

      <div className="nav-buttons">
        <Link to="/register" className="register-btn">
          Sign Up
        </Link>
        
        <Link to="/login" className="login-btn">
          Login
        </Link>
      </div>
    </nav>
  )
}

export default Navbar

