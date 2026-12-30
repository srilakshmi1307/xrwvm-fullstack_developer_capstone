import React, { useState } from 'react';
import './Register.css';
import Header from '../Header/Header';

const Register = () => {
  const [userName, setUserName] = useState('');
  const [firstName, setFirstName] = useState('');
  const [lastName, setLastName] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');

  const register = async (e) => {
    e.preventDefault();

    try {
      const response = await fetch(
        window.location.origin + '/djangoapp/register',
        {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            userName,
            firstName,
            lastName,
            email,
            password
          })
        }
      );

      const data = await response.json();

      if (data.status === 'Authenticated') {
        sessionStorage.setItem('username', data.userName);
        alert('Registration successful!');
        window.location.href = '/dealers';
      } else {
        alert(data.error || 'Registration failed. Please try again.');
      }
    } catch (error) {
      console.error('Registration error:', error);
      alert('Unable to register. Please try again.');
    }
  };

  return (
    <div>
      <Header />
      <div className="register_container">
        <h2 className="header">Register</h2>

        <form onSubmit={register}>
          <div className="inputs">
            <input className="input_field" type="text"
              placeholder="Username" required
              value={userName}
              onChange={(e) => setUserName(e.target.value)} />

            <input className="input_field" type="text"
              placeholder="First Name" required
              value={firstName}
              onChange={(e) => setFirstName(e.target.value)} />

            <input className="input_field" type="text"
              placeholder="Last Name" required
              value={lastName}
              onChange={(e) => setLastName(e.target.value)} />

            <input className="input_field" type="email"
              placeholder="Email" required
              value={email}
              onChange={(e) => setEmail(e.target.value)} />

            <input className="input_field" type="password"
              placeholder="Password" required
              value={password}
              onChange={(e) => setPassword(e.target.value)} />

            <div className="submit_panel">
              <button className="submit" type="submit">
                Register
              </button>
            </div>
          </div>
        </form>
      </div>
    </div>
  );
};

export default Register;
