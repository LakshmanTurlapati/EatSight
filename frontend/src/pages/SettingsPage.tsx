import { useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuthStore, useThemeStore } from '../store';
import Layout from '../components/layout/Layout';
import Card from '../components/common/Card';
import Button from '../components/common/Button';
import { ThemeToggle } from '../components/settings';
import Loading from '../components/common/Loading';

export default function SettingsPage() {
  const navigate = useNavigate();
  const { user, checkAuth, logout } = useAuthStore();
  const { theme } = useThemeStore();

  useEffect(() => {
    checkAuth();
  }, [checkAuth]);

  useEffect(() => {
    if (!user) {
      navigate('/login');
    }
  }, [user, navigate]);

  if (!user) {
    return <Loading />;
  }

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  return (
    <Layout title="Settings">
      <div className="max-w-2xl space-y-6">
        <Card>
          <h3 className="text-lg font-bold mb-4">Account</h3>
          <div className="space-y-4">
            <div>
              <label className="text-sm text-gray-600 dark:text-gray-400">Email</label>
              <p className="font-medium">{user.email}</p>
            </div>
            <div>
              <label className="text-sm text-gray-600 dark:text-gray-400">Member Since</label>
              <p className="font-medium">
                {user.created_at ? new Date(user.created_at).toLocaleDateString() : 'N/A'}
              </p>
            </div>
          </div>
        </Card>

        <Card>
          <h3 className="text-lg font-bold mb-4">Appearance</h3>
          <div className="flex items-center justify-between">
            <div>
              <p className="font-medium">Dark Mode</p>
              <p className="text-sm text-gray-600 dark:text-gray-400">
                Currently using {theme} theme
              </p>
            </div>
            <ThemeToggle />
          </div>
        </Card>

        <Card>
          <h3 className="text-lg font-bold mb-4">Danger Zone</h3>
          <Button variant="danger" fullWidth onClick={handleLogout}>
            Logout
          </Button>
        </Card>
      </div>
    </Layout>
  );
}
