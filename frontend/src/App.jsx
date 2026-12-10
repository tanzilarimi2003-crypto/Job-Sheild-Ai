
import { Routes, Route } from 'react-router-dom';

import Home from './pages/Home';
import Login from './pages/Login';
import Register from './pages/Register';
import Dashboard from './pages/Dashboard';
import FakeJobDetector from './pages/FakeJobDetector';
import CVBuilder from './pages/CVBuilder';
import MyCV from './pages/MyCV';
import SkillRecommendation from './pages/SkillRecommendation';
import JobCVMatcher from './pages/JobCVMatcher';
import History from './pages/History';
import Profile from './pages/Profile';

import ProtectedRoute from './components/ProtectedRoute';

function App() {
  return (
    <Routes>

      {/* Public Routes */}
      <Route path="/" element={<Home />} />
      <Route path="/login" element={<Login />} />
      <Route path="/register" element={<Register />} />

      {/* Protected Routes */}
      <Route element={<ProtectedRoute />}>
        <Route path="/dashboard" element={<Dashboard />} />
        <Route path="/fake-job-detector" element={<FakeJobDetector />} />
        <Route path="/cv-builder" element={<CVBuilder />} />
        <Route path="/my-cv" element={<MyCV />} />
        <Route path="/skill-recommendation" element={<SkillRecommendation />} />
        <Route path="/job-cv-matcher" element={<JobCVMatcher />} />
        <Route path="/history" element={<History />} />
        <Route path="/profile" element={<Profile />} />
      </Route>

    </Routes>
  );
}

export default App;
