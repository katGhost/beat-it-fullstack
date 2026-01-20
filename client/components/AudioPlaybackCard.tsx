'use client'


import react from 'react';
import { useState } from 'react';
import { useAuth } from ''


export default function AudioPlayback() {

    return (
        <>
            <audio controls>
                <source type="audio/mp3" />
            </audio>
        </>
    );
}