import { Routes, Route, Navigate } from 'react-router-dom';
import { useEffect } from 'react';
import { useAuthStore } from './hooks/useAuthStore';
import { authService } from './services/auth';

// Pages
import Login from './pages/Login';
import Register from './pages/Register';
import Dashboard from './pages/Dashboard';
import CreateVideo from './pages/CreateVideo';
import VideoDetail from './pages/VideoDetail';
import Profile from './pages/Profile';

// Components
import Layout from './components/Layout';
import ProtectedRoute from './components/ProtectedRoute';

function App() {
  const { isAuthenticated, setUser, setLoading, accessToken } = useAuthStore();

  useEffect(() => {
    const loadUser = async () => {
      if (accessToken && !isAuthenticated) {
        setLoading(true);
        try {
          const user = await authService.getCurrentUser();
          setUser(user);
        } catch (error) {
          // Token invalid, will be handled by interceptor
        } finally {
          setLoading(false);
        }
      }
    };

    loadUser();
  }, [accessToken]);

  return (
    <Routes>
      {/* Public routes */}
      <Route path="/login" element={<Login />} />
      <Route path="/register" element={<Register />} />

      {/* Protected routes */}
      <Route
        path="/"
        element={
          <ProtectedRoute>
            <Layout />
          </ProtectedRoute>
        }
      >
        <Route index element={<Navigate to="/dashboard" replace />} />
        <Route path="dashboard" element={<Dashboard />} />
        <Route path="create" element={<CreateVideo />} />
        <Route path="videos/:id" element={<VideoDetail />} />
        <Route path="profile" element={<Profile />} />
      </Route>

      {/* Catch all */}
      <Route path="*" element={<Navigate to="/dashboard" replace />} />
    </Routes>
  );
}

export default App;
