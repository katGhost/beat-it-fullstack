'use client'


import api from '../../lib/api';
import { useState } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '../../context/AuthContext';


export function CustomCard({ children }: { children: React.ReactNode }) {

    return (
        <div className="mb-4 border-none mx-auto bg-white dark:bg-neutral-900 rounded-lg shadow-md">
            <div className="mx-auto px-6 py-4 flex justify-between items-center">
                {children}
            </div>
        </div>
    );
}

export default function User() {
    const [msg, setMsg] = useState('');
    const [error, setError] = useState<string>('');
    //const router = useRouter();
    const { logout } = useAuth();

    const displayUser = async () => {
        try{
            const response = await api.get('/api/user');
            setMsg(response.data.msg)
        }
        catch (err: any) {
            setError('Failed to fetch user data');
        }
    }
    

    displayUser();

    if (error) return <p>{error}</p>

    return (
        <div className="w-full py-6 px-10 mx-auto">
            <CustomCard>
                <h3 className="text-lg font-bold text-white dark:text-white">{msg}</h3>
                <button onClick={logout}>Logout</button>
            </CustomCard>
            <CustomCard>
                <div>
                    <h2>Theme Settings</h2>
                </div>
            </CustomCard>
            <CustomCard>
                <div>
                    <h2>Some more preferences dropdown</h2>
                </div>
            </CustomCard>
            <CustomCard>
                <div>
                    <h2>Logout Settings</h2>
                </div>
            </CustomCard>
            
        </div>

        
    );
}
