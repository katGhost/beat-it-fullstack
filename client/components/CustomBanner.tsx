'use client'

import React from 'react';
import axios from 'axios';
import { useState } from 'react';

export default function Signup() {
    // const [password, setPassword] = useState('');
    // const [username, setUsername] = useState('');
    // const [email, setEmail] = useState('');

    // // Handle sign up
    // const handleSignup = async (e: React.FormEvent) => {
    //     e.preventDefault();
    //     const data = {
    //         username: username,
    //         email: email,
    //         password: password
    //     };

    //     try{
    //         const response = await axios.post('http://localhost:5000/auth/signup', {
    //             username, email, password
    //         }, { headers: { 'Content-Type': 'application/json' } }
    //         );
            
    //         localStorage.setItem("acces_token", response.data.access_token);
    //         alert("Login Success!");
    //         console.log("Sign up success: ", response.data);
    //     }
    //     catch (err: any){
    //         console.error(
    //             err.response?.data || err.message
    //         );
    //     }
    // };

    // const handleUsernameChange = (e) => {
    //     setUsername(e.target.value);
    // }

    // const handleEmailChange = (e) => {
    //     setEmail(e.target.value);
    // }
    
    // const handlePasswordChange = (e) => {
    //     setPassword(e.target.value);
    // }

    return (
        <div >

            <div className="border-none mx-auto bg-white dark:bg-neutral-900 rounded-lg shadow-md">
                <div className="mx-auto px-4 py-2 flex justify-between items-center">
                </div>
            </div>
            
        </div>
    );
}

