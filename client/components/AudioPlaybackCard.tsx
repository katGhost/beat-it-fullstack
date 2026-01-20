'use client'

import React, { useRef } from 'react';
import { FaCirclePlay } from "react-icons/fa6";
import { IoPlaySkipForward, IoPlaySkipBack } from "react-icons/io5";


export default function AudioPlayback() {
    const audioRef = useRef<HTMLAudioElement | null>(null);

    // play audio logic
    const playAudio = () => {
        audioRef.current?.play();
    }

    // Pause audio
    const pauseAudio = () => {
        audioRef.current?.pause();
    }

    const playAndPause = () => {
        if (!audioRef.current?.paused) {
            pauseAudio();
        } else {
            playAudio();
        }
    }

    return (
        <>
            <div className="flex mx-auto p-4">
                <div className="flex-1">
                    Artist information
                </div>
                <div className="flex flex-1">
                    <audio
                        id="audioPlayer"
                        //src={}
                        ref={audioRef}
                    />
                    <button className="flex">
                        <IoPlaySkipBack size="24" />
                    </button>
                    <button
                        className="flex gap-5"
                        onClick={playAndPause}
                    >
                        <FaCirclePlay size="24" />
                    </button>
                    <button className="flex gap-5">
                        <IoPlaySkipForward size="24" />
                    </button>
                </div>
            </div>
            
        </>
    );
}