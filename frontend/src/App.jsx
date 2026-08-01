import { Routes, Route } from 'react-router-dom'
import Login from './pages/Login.jsx'

// Each <Route> maps a URL path to a component. Right now we only have
// Login — we'll add "/repo" (add-a-repo screen) and "/dashboard"
// (filter + timeline) in the next steps, once the backend session
// piece exists for them to depend on.
function App() {
  return (
    <Routes>
      <Route path="/" element={<Login />} />
    </Routes>
  )
}

export default App