import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'
import App from './App.jsx'
import './index.css'

// createRoot + render is how React 18 attaches your component tree to the
// actual DOM node (#root, from index.html).
// BrowserRouter wraps everything so any component inside can use routing
// (links, redirects, "what page am I on") via react-router-dom.
createRoot(document.getElementById('root')).render(
  <StrictMode>
    <BrowserRouter>
      <App />
    </BrowserRouter>
  </StrictMode>,
)