import { useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuthStore } from '../store';
import { LoginForm } from '../components/auth';
import Layout from '../components/layout/Layout';

export default function LoginPage() {
  const navigate = useNavigate();
  const { user } = useAuthStore();

  useEffect(() => {
    if (user) {
      navigate('/');
    }
  }, [user, navigate]);

  return (
    <Layout title="EatSight">
      <LoginForm />
    </Layout>
  );
}
