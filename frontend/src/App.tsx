import { Routes, Route } from 'react-router-dom'
import { Home } from './pages/Home'
import { NewHome } from './pages/NewHome'
import { TypingInterface } from './pages/TypingInterface'
import { TypingReport } from './pages/TypingReport'
import { Assessment } from './pages/Assessment'
import { Results } from './pages/Results'
import { Drills } from './pages/Drills'
import { Login } from './pages/Login'
import { Register } from './pages/Register'

function App() {
  return (
    <Routes>
      {/* New Typing Fluency Platform */}
      <Route path="/" element={<NewHome />} />
      <Route path="/typing/:sessionToken" element={<TypingInterface />} />
      <Route path="/report/:sessionToken" element={<TypingReport />} />

      {/* Legacy Routes */}
      <Route path="/legacy" element={<Home />} />
      <Route path="/assessment/:sessionToken" element={<Assessment />} />
      <Route path="/results/:sessionToken" element={<Results />} />
      <Route path="/drills" element={<Drills />} />
      <Route path="/login" element={<Login />} />
      <Route path="/register" element={<Register />} />
    </Routes>
  )
}

export default App

