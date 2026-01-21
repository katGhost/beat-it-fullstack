'use client'

import api from '../../lib/api';
import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '../../context/AuthContext';
import Link from 'next/link';
import AudioPlayback from '@/components/AudioPlaybackCard';


export default function Dashboard() {
  //const [message, setMessage] = useState<string>("loading...");
  const [error, setError] = useState<string>('');
  const [checkingAuth, setCheckingAuth] = useState('');
  const router = useRouter();
  const { isAuthenticated, logout } = useAuth();

  useEffect(() => {
    if (!isAuthenticated) {
      router.push('/auth/login');
      return;
    }

    // token exists, backend will verify
    const fetchUserData = async () => {
      try{
        const res = await api.get('/api/home');
        console.log(res.data.message);
      }
      catch (err: any)
      {
        // if token is invalid or expired
        if (err?.response.status == 401) {
          localStorage.removeItem('access_token');  // remove token
          router.push('/auth/login'); // redirect user to login
        }
        else {
          setError('Something went wrong!');
        }
      }
    };

    fetchUserData();
  }, [isAuthenticated, router]);

  // check auth session
  if (checkingAuth) return <p>Checking session...</p>

  // handle error
  if (error) return <p>{error}</p>

  return (
    <div className="min-h-screen">
      {/* You and search navigator */}
      <div className="flex-1 px-4 py-4">
        <div className="mx-auto bg-white dark:bg-neutral-900 rounded-lg shadow-md">
          <div className="flex items-center justify-between px-4 py-2">
            <Link
              href="/user"
              className="text-md font-medium text-gray-500 hover:text-zinc-700 dark:text-gray-300"
            >
              Me
            </Link>

            <button
              onClick={logout}
              className="text-md font-medium text-gray-500 hover:text-zinc-700 dark:text-gray-300"
            >
              Logout
            </button>
          </div>
        </div>
      </div>


      {/* Music navigator */}
      <div className="mx-auto px-4 py-2 flex justify-between items-center">
        {/* header */}
        <div className="border-none mx-auto bg-white dark:bg-neutral-900 rounded-lg shadow-md">
          {/* music stuff navigator */}
          <div className="mx-auto px-4 py-2 flex justify-between items-center">
            {/* Links*/}
            <div className="dark:hover:bg-neutral-950 px-4 py-2 rounded">
              <Link href="/tracks" className="text-md font-medium text-gray-500 hover:text-zinc-700 dark:text-gray-300 dark:hover:text-gray-300">Tracks</Link>
            </div>
            <div className="dark:hover:bg-neutral-950 px-4 py-2 rounded">
              <Link href="/artists" className="text-md font-medium text-gray-500 hover:text-zinc-700 dark:text-gray-300 dark:hover:text-gray-300">Artists</Link>
            </div>
            <div className="dark:hover:bg-neutral-950 px-4 py-2 rounded">
              <Link href="/albums" className="text-md font-medium text-gray-500 hover:text-zinc-700 dark:text-gray-300 dark:hover:text-gray-300">Albums</Link>
            </div>
            <div className="dark:hover:bg-neutral-950 px-4 py-2 rounded">
              <Link href="/albums" className="text-md font-medium text-gray-500 hover:text-zinc-700 dark:text-gray-300 dark:hover:text-gray-300">Spotify</Link>
            </div>
            <div className="dark:hover:bg-neutral-950 px-4 py-2 rounded">
              <Link href="/albums" className="text-md font-medium text-gray-500 hover:text-zinc-700 dark:text-gray-300 dark:hover:text-gray-300">Deezer</Link>
            </div>
          </div>
        </div>

        {/* main content goes here */}

      </div>
    </div>
    
    
  );
}
