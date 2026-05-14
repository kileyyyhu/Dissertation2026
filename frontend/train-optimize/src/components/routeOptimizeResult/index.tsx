'use client';

import { useState } from "react";
import { useMemo } from "react";

type WeatherInfo = {
    condition?: string;
    temperature?: number;
};

type RouteNode = {
    crs: string;
    name: string;
    lat: number;
    lon: number;
};

type RouteNodeWithWeatherInfo = RouteNode & {
    weather?: WeatherInfo;
};

type RouteOptimizeResultProps = {
    route: RouteNodeWithWeatherInfo[];
    start: string;
    end: string;
    scenario: string;
};


export default function RouteOptimizeResult({route, start, end, scenario}:RouteOptimizeResultProps){
    
    const cache_key = useMemo(
        () => `${start}-${end}-${scenario}`,
        [start,end,scenario]
    );

    const [weatherCache, setWeatherCache] = useState<Record<string, RouteNodeWithWeatherInfo[]>>({});

    const[mode, setMode] = useState<"normal" | "weather_impact">("normal");

    const [loading, setLoading] = useState(false);

    const isAltLoading = loading && mode === "weather_impact";

    const showRoute = mode === "normal" ? route ?? [] : weatherCache[cache_key] ?? [];
    
    
    const handleRouteButton = async () => {

        if(mode === "normal") {
            setLoading(true);

            try{
                if(!weatherCache[cache_key]){
                    // show the Find alternative route option
                    const res = await fetch("http://127.0.0.1:8000/api/search/", {
                        method: "POST",
                        headers: {"Content-Type": "application/json"},
                        body: JSON.stringify({
                            start,
                            end,
                            scenario,
                            mode: "weather_impact"
                        })
                    });

                    if(!res.ok) {
                        console.error("Route API failed")
                        console.error(await res.text());
                        return;
                    }

                    const data = await res.json();

                    const stations = data.stations;

                    setWeatherCache(prev => ({
                        ...prev,
                        [cache_key]: stations
                    }));

                    // switch mode after data is ready
                    setMode("weather_impact");
                } else{
                    // already got the data
                    setMode("weather_impact");
                }  

            }finally{
                setLoading(false);
            }
            
        }else{
            // show the Normal route option
            setMode("normal");
        }
    
    };

    return(
        <div className="flex justify-center items-center w-full">

            {/* Optimize Card */}
            <div className="bg-cardbackground p-8 rounded-2xl w-full max-w-md text-white">
                {/* Title */}
                <h1 className="text-white text-2xl mb-6 font-bold">Route optimization result</h1>
                <p className="text-white text-2xl mb-6 font-bold">Test message1</p>
                <p className="text-white text-2xl mb-6 font-bold">Test weather message2</p>

                {/* Route display */}
                <div className="mb-6">
                    <p className="text-sm font-semibold mb-2">Route</p>

                    <div className="flex flex-col items-start gap-1 text-lg font-bold">
                        {isAltLoading ? (
                            <p className="text-white">
                                Loading alternative route..
                            </p>
                        ):(
                            showRoute.map((node,index) => (
                                <div key={node.crs} className="flex flex-col items-start">
                                    <span>{node.crs}</span>
                                    {index !== showRoute.length-1 && (
                                        <span className="text-white font-bold ml-1">
                                            →
                                        </span>
                                    )}
                                </div>
                            ))
                        )}
                        
                    </div>
                </div>
                <button 
                    className="bg-searchbutton text-white font-semibold py-2 rounded w-full"
                    onClick={handleRouteButton}
                    disabled={loading}
                >   
                    {loading
                        ? "Loading routes..."
                        : mode === "normal"
                            ?"Find alternative routes"
                            :"Show normal routes"
                    }                    
                </button>
            </div>
        </div>
    )
}